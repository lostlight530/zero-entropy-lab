"""Never append a new genesis after an unreadable linked-ledger tail."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src/kernel"))
sys.path.insert(0, str(ROOT / "src/kernel/memory"))
from cortex import Cortex


class LedgerWriteContractTests(unittest.TestCase):
    def test_corrupted_tail_is_preserved_and_append_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cortex = Cortex(db_path=root / "cortex.db", project_root=root)
            try:
                target = cortex.knowledge_path / "entities" / "concept.jsonl"
                original = b'{"hash":"old"}\ntruncated-json\n'
                target.write_bytes(original)
                with self.assertRaises(ValueError):
                    cortex._log_to_jsonl("entities", "concept", {"id": "a"})
                self.assertEqual(target.read_bytes(), original)
            finally:
                cortex.conn.close()
