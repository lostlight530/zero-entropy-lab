import http.server
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest import mock


PROJECT_ROOT = Path(__file__).parent.parent
KERNEL_ROOT = PROJECT_ROOT / "src" / "kernel"
for path in (KERNEL_ROOT, *(KERNEL_ROOT / layer for layer in (
    "protocol", "memory", "cognitive", "sensory", "orchestration"
))):
    sys.path.insert(0, str(path))

from nexus import NexusHandler, active_ledger_files
import hive as hive_module
import mcp as mcp_module


def load_test_runner():
    runner_path = Path(__file__).with_name("run_tests.py")
    spec = importlib.util.spec_from_file_location("nexus_test_runner", runner_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ReconfigurableStream:
    def __init__(self):
        self.options = None

    def reconfigure(self, **options):
        self.options = options


class TestRuntimeHygiene(unittest.TestCase):
    def test_runner_configures_unicode_safe_output(self):
        runner = load_test_runner()
        stream = ReconfigurableStream()

        runner.configure_output(stream)

        self.assertEqual(stream.options, {"errors": "backslashreplace"})

    def test_runner_forces_utf8_for_child_processes(self):
        runner = load_test_runner()

        environment = runner.build_test_environment({"PYTHONIOENCODING": "gbk"})

        self.assertEqual(environment["PYTHONIOENCODING"], "utf-8")
    def test_request_handler_closes_cortex_when_finished(self):
        handler = NexusHandler.__new__(NexusHandler)
        handler.cortex = mock.Mock()

        with mock.patch.object(http.server.SimpleHTTPRequestHandler, "finish"):
            handler.finish()

        handler.cortex.close.assert_called_once_with()

    def test_cortex_search_closes_temporary_connection(self):
        cortex = mock.Mock()
        cortex.search.return_value = []
        context = mock.MagicMock()
        context.__enter__.return_value = cortex

        with mock.patch.object(mcp_module, "Cortex", return_value=context):
            mcp_module.CortexSearchSkill().execute("system")

        context.__exit__.assert_called_once()

    def test_hive_closes_socket_when_bind_fails(self):
        hive = hive_module.HiveMind.__new__(hive_module.HiveMind)
        hive.mcast_grp = "224.0.0.50"
        hive.mcast_port = 5050
        hive._running = True
        sock = mock.Mock()
        sock.bind.side_effect = OSError("denied")

        with mock.patch.object(hive_module.socket, "socket", return_value=sock):
            hive._listen_loop()

        sock.close.assert_called_once_with()

    def test_rebuild_selects_only_active_ledgers(self):
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            active_entity = root / "entities" / "concept.jsonl"
            active_relation = root / "relations" / "canonical.jsonl"
            archived = root / "archive" / "sealed" / "concept.jsonl"
            for path in (active_entity, active_relation, archived):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("{}\n", encoding="utf-8")

            selected = active_ledger_files(root)

            self.assertEqual(selected, [active_entity, active_relation])

class TestCognitiveMetricContract(unittest.TestCase):
    def test_weight_orphan_count_and_journal_observation(self):
        import tempfile
        from cortex import Cortex
        from reason import ReasoningEngine

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = root / "test.db"
            with Cortex(db_path=db, project_root=root) as cortex:
                for i in range(5):
                    cortex.add_entity(str(i), "concept", str(i), "", save_to_disk=False)
                cortex.conn.execute("UPDATE entities SET weight = 3.5")
                cortex.conn.execute("DROP TABLE journal")
                engine = ReasoningEngine.__new__(ReasoningEngine)
                engine.cortex = cortex
                engine.db_path = db
                engine._awaken_pagerank = lambda: []
                result = engine.ponder()
                self.assertIn("MEAN_NODE_WEIGHT: 3.50", result["telemetry"])
                self.assertIn("JOURNAL_ROWS: NOT_MEASURED", result["telemetry"])
                self.assertIn("TOPOLOGY: FRAGMENTED_5_ORPHANS", result["baseline"])
                self.assertFalse(any(x.startswith("GRAPH_DENSITY") for x in result["telemetry"]))

    def test_pagerank_display_disambiguates_duplicate_names(self):
        import tempfile
        from cortex import Cortex
        from reason import ReasoningEngine

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with Cortex(db_path=root / "test.db", project_root=root) as cortex:
                cortex.add_entity("repo_a_readme", "concept", "README.md", "", save_to_disk=False)
                cortex.add_entity("repo_b_readme", "concept", "README.md", "", save_to_disk=False)
                engine = ReasoningEngine.__new__(ReasoningEngine)
                engine.cortex = cortex
                formatter = getattr(engine, "_format_pagerank_top_nodes", None)
                self.assertTrue(callable(formatter))
                labels = formatter([(0.5, "repo_a_readme"), (0.4, "repo_b_readme")])
                self.assertEqual(labels, ["README.md (id=repo_a_readme)_0.50", "README.md (id=repo_b_readme)_0.40"])

class TestRebuildContract(unittest.TestCase):
    def setUp(self):
        import tempfile
        from cortex import Cortex

        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.cortex = Cortex(db_path=root / "test.db", project_root=root)
        self.addCleanup(self.cortex.close)
        self.entity_path = self.cortex.knowledge_path / "entities" / "concept.jsonl"
        self.relation_path = self.cortex.knowledge_path / "relations" / "canonical.jsonl"

    @staticmethod
    def entity(identity):
        return {"id": identity, "type": "concept", "name": identity, "desc": ""}

    def write_records(self, path, records):
        import json
        data = "".join(json.dumps(record) + "\n" for record in records).encode("utf-8")
        path.write_bytes(data)
        return data

    def counts(self):
        return tuple(self.cortex.conn.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
                     for table in ("entities", "relations"))

    def rebuild(self):
        import nexus
        with mock.patch.object(nexus, "Cortex", return_value=self.cortex), \
             mock.patch.object(sys, "argv", ["nexus.py", "rebuild"]), \
             mock.patch.object(nexus.logger, "info") as log:
            nexus.main()
        return "\n".join(str(call.args[0]) for call in log.call_args_list)

    def test_bad_json_after_batch_threshold_fails_before_restore(self):
        original = self.write_records(self.entity_path, [self.entity(str(i)) for i in range(1001)])
        corrupted = original + b"{truncated\n"
        self.entity_path.write_bytes(corrupted)
        with self.assertRaisesRegex(ValueError, r"entities/concept.jsonl:1002"):
            self.rebuild()
        self.assertEqual((0, 0), self.counts())
        self.assertEqual(corrupted, self.entity_path.read_bytes())

    def test_invalid_record_shapes_fail_before_restore(self):
        for invalid in ({}, [], {"id": "bad", "type": "concept", "name": 42},
                        {"src": "one", "relation": "links", "dst": "one"}):
            with self.subTest(invalid=invalid):
                original = self.write_records(self.entity_path, [self.entity("one"), invalid])
                with self.assertRaisesRegex(ValueError, r"entities/concept.jsonl:2"):
                    self.rebuild()
                self.assertEqual((0, 0), self.counts())
                self.assertEqual(original, self.entity_path.read_bytes())

    def test_invalid_relation_fails_before_restore(self):
        self.write_records(self.entity_path, [self.entity("one")])
        original = self.write_records(self.relation_path, [{"src": "one", "relation": "links"}])
        with self.assertRaisesRegex(ValueError, r"relations/canonical.jsonl:1"):
            self.rebuild()
        self.assertEqual((0, 0), self.counts())
        self.assertEqual(original, self.relation_path.read_bytes())

    def test_dangling_relation_rejected_even_with_database_only_endpoint(self):
        self.cortex.add_entity("database-only", "concept", "database-only", "", save_to_disk=False)
        original_entities = self.write_records(self.entity_path, [self.entity("one")])
        for invalid in ({"src": "one", "relation": "links", "dst": "absent"},
                        {"src": "database-only", "relation": "links", "dst": "one"}):
            with self.subTest(invalid=invalid):
                original_relations = self.write_records(self.relation_path, [invalid])
                with self.assertRaisesRegex(ValueError, r"relations/canonical.jsonl:1.*endpoint"):
                    self.rebuild()
                self.assertEqual((1, 0), self.counts())
                self.assertEqual(original_entities, self.entity_path.read_bytes())
                self.assertEqual(original_relations, self.relation_path.read_bytes())

    def test_valid_batches_and_native_optional_defaults(self):
        entities = [self.entity(str(i)) for i in range(1001)]
        entities[-1].pop("type")
        relations = [{"src": str(i), "dst": "1000"} for i in range(1001)]
        before_entities = self.write_records(self.entity_path, entities)
        before_relations = self.write_records(self.relation_path, relations)
        with mock.patch.object(self.cortex, "add_entities_batch", wraps=self.cortex.add_entities_batch) as e_batch, \
             mock.patch.object(self.cortex, "connect_entities_batch", wraps=self.cortex.connect_entities_batch) as r_batch:
            result = self.rebuild()
        self.assertIn("parsed=2002", result)
        self.assertIn("inserted_entities=1001", result)
        self.assertIn("inserted_relations=1001", result)
        self.assertIn("existing_or_duplicate=0", result)
        self.assertEqual((1001, 1001), self.counts())
        for calls in (e_batch.call_args_list, r_batch.call_args_list):
            self.assertEqual([1000, 1], [len(call.args[0]) for call in calls])
            self.assertTrue(all(call.kwargs == {"save_to_disk": False} for call in calls))
        self.assertEqual("concept", self.cortex.conn.execute("SELECT type FROM entities WHERE id='1000'").fetchone()[0])
        self.assertEqual("connected", self.cortex.conn.execute("SELECT relation FROM relations LIMIT 1").fetchone()[0])
        self.assertEqual(before_entities, self.entity_path.read_bytes())
        self.assertEqual(before_relations, self.relation_path.read_bytes())

    def test_duplicate_records_count_actual_insertions_separately(self):
        original_entities = self.write_records(self.entity_path, [self.entity("one"), self.entity("one")])
        original_relations = self.write_records(self.relation_path, [{"src": "one", "relation": "links", "dst": "one"}])
        first = self.rebuild()
        self.assertIn("parsed=3", first)
        self.assertIn("inserted_entities=1", first)
        self.assertIn("inserted_relations=1", first)
        self.assertIn("existing_or_duplicate=1", first)
        self.assertEqual((1, 1), self.counts())
        second = self.rebuild()
        self.assertIn("parsed=3", second)
        self.assertIn("inserted_entities=0", second)
        self.assertIn("inserted_relations=0", second)
        self.assertIn("existing_or_duplicate=3", second)
        self.assertEqual((1, 1), self.counts())
        self.assertEqual(original_entities, self.entity_path.read_bytes())
        self.assertEqual(original_relations, self.relation_path.read_bytes())


if __name__ == "__main__":
    unittest.main()
