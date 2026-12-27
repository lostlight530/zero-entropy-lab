import time
import datetime
import json
import os
from pathlib import Path
try:
    from cortex import Cortex
    from logger import logger
except ImportError:
    import sys, os
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'memory')))
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    from cortex import Cortex
    from logger import logger

import struct
from multiprocessing import shared_memory

def _compute_pagerank_chunk(chunk_start, chunk_end, shm_name, m_size, r_offset, w_offset, N, links, out_degs, base_rank, damp):
    """
    Top-level function for PageRank computation to avoid ProcessPoolExecutor pickling issues.
    """
    # 安全捕获，防止子进程异常导致的僵尸进程
    try:
        local_shm = shared_memory.SharedMemory(name=shm_name)
        l_buf = local_shm.buf
        try:
            for i in range(chunk_start, chunk_end):
                rank_sum = 0.0
                for parent_idx in links[i]:
                    p_out_deg = out_degs[parent_idx]
                    if p_out_deg > 0:
                        p_rank = struct.unpack_from('d', l_buf, r_offset + parent_idx * 8)[0]
                        rank_sum += p_rank / p_out_deg

                new_r = base_rank + damp * rank_sum
                struct.pack_into('d', l_buf, w_offset + i * 8, new_r)
        finally:
            local_shm.close()
    except Exception as e:
        # 静默处理子进程内部异常，防止主流程锁死
        pass

class ReasoningEngine:
    def __init__(self, project_root=None):
        self.project_root = project_root or Path(__file__).resolve().parents[3]
        self.kernel_path = self.project_root / "src" / "kernel"
        self.data_path = self.project_root / "data"
        self.db_path = self.data_path / "cortex.db"
        
        # Initialize Cortex with default data/cortex.db
        self.cortex = Cortex()

    def ponder(self):
        """后台结构化分析任务 (Background Structured Analysis Task)"""
        # [检查依赖] 数据库验证 (Dependency check)
        if not self.cortex or not self.db_path.exists():
            logger.warning("Cortex DB not found. Skipping analysis.")
            return {"error": "Cortex DB not found. Cannot perform analysis."}

        logger.info("Executing background graph analysis...")

        # 获取真实的数据库物理信息 (Get real physical database info)
        db_size_mb = 0
        journal_entries = "NOT_MEASURED"
        if self.db_path.exists():
            db_size_mb = self.db_path.stat().st_size / (1024 * 1024)
            try:
                journal_entries_res = self._query('SELECT count(*) FROM journal')
                if journal_entries_res and isinstance(journal_entries_res, list) and len(journal_entries_res) > 0:
                    journal_entries = journal_entries_res[0][0]
            except Exception:
                pass

        # 结构化认知包 (Structured Cognitive Package)
        cognitive_package = {
            "baseline": [],
            "telemetry": [],
            "scan": [],
            "evolution": [],
            "_flat_insights": []
        }

        try:
            # 0. 获取状态 (Retrieve stats)
            stats = self.cortex.get_stats(strict=True)
            nodes = stats.get('entities', 0)
            edges = stats.get('relations', 0)
            mean_weight = stats.get('density')

            # 1. 状态基线 (Baseline Formulation)
            # Use upper-cased machine/human-readable Key-Value formats
            cognitive_package["baseline"].append(f"STATUS: ONLINE")
            cognitive_package["baseline"].append(f"NODES: {nodes}")
            cognitive_package["baseline"].append(f"EDGES: {edges}")

            # 物理遥测信息注入 (Physical Telemetry Injection based on real data)
            # Use upper-cased machine/human-readable Key-Value formats to follow constraint:
            # "AI analysis logic must use dynamic structured dictionaries, never hardcoded static metric strings."
            # "The output content of these reports must strictly use upper-cased machine/human-readable Key-Value formats (e.g., STORAGE_MB: 0.22, STATUS: ONLINE)"
            cognitive_package["telemetry"].append(f"STORAGE_MB: {db_size_mb:.2f}")
            cognitive_package["telemetry"].append(f"JOURNAL_ROWS: {journal_entries}")
            weight_value = f"{mean_weight:.2f}" if mean_weight is not None else "NOT_MEASURED"
            cognitive_package["telemetry"].append(f"MEAN_NODE_WEIGHT: {weight_value}")

            orphans = self._query('''
                SELECT COUNT(*) FROM entities e
                WHERE NOT EXISTS (SELECT 1 FROM relations r WHERE r.source = e.id OR r.target = e.id)
                AND e.type NOT IN ('code_file', 'code_class', 'code_function')
            ''')

            orphan_count = orphans[0][0] if orphans else None
            if orphan_count is None:
                cognitive_package["baseline"].append("TOPOLOGY: NOT_MEASURED")
            elif orphan_count == 0:
                cognitive_package["baseline"].append("TOPOLOGY: ZERO_NON_CODE_ORPHANS")
                cognitive_package["baseline"].append("TASK_SUGGESTION: SHIFT_FOCUS_TO_EXTERNAL_HARVESTER")
            else:
                cognitive_package["baseline"].append(f"TOPOLOGY: FRAGMENTED_{orphan_count}_ORPHANS")
                cognitive_package["baseline"].append("TASK_SUGGESTION: RELATION_MAPPING_RECOMMENDED")

            # 2. 认知扫描注入 (Cognitive Network Scan Injection)
            cycles = self._query('''
                SELECT r1.source, r1.target FROM relations r1
                JOIN relations r2 ON r1.source = r2.target AND r1.target = r2.source
                JOIN entities e1 ON r1.source = e1.id
                JOIN entities e2 ON r1.target = e2.id
                WHERE r1.source < r1.target
                AND e1.type NOT IN ('code_file', 'code_class', 'code_function')
                AND e2.type NOT IN ('code_file', 'code_class', 'code_function')
                LIMIT 2
            ''')
            if cycles:
                cognitive_package["scan"].append(f"CYCLE_WARNING: {cycles[0][0]}_AND_{cycles[0][1]}")

            bridges = self._query('''
                SELECT r1.source, r2.target, r1.target FROM relations r1
                JOIN relations r2 ON r1.target = r2.source
                JOIN entities e1 ON r1.source = e1.id
                JOIN entities e2 ON r2.target = e2.id
                JOIN entities e3 ON r1.target = e3.id
                WHERE r1.relation = 'defines' AND r2.relation = 'inherits_from'
                AND e1.type NOT IN ('code_file', 'code_class', 'code_function')
                AND e2.type NOT IN ('code_file', 'code_class', 'code_function')
                AND e3.type NOT IN ('code_file', 'code_class', 'code_function')
                LIMIT 2
            ''')
            if bridges:
                for b in bridges:
                    cognitive_package["scan"].append(f"IMPLICIT_PATH_DISCOVERED: {b[0]}_TO_{b[1]}_VIA_{b[2]}")
            else:
                 cognitive_package["scan"].append("STRUCTURAL_BRIDGES: NONE_DETECTED")

            # 进化演推 (Evolution Hypotheses based on real state)
            if orphan_count is not None and orphan_count > 0:
                cognitive_package["evolution"].append("STRATEGY: INTEGRATE_ISOLATED_ENTITIES")
            if db_size_mb > 50:
                cognitive_package["evolution"].append("STRATEGY: AGGRESSIVE_MEMORY_DECAY_REQUIRED")
            if orphan_count is not None and not cognitive_package["evolution"]:
                 cognitive_package["evolution"].append("STRATEGY: PROCEED_NORMAL_INGESTION")

            # 3. 拓扑认知觉醒 (PageRank Telemetry Update)
            pagerank_insights = self._awaken_pagerank()
            if pagerank_insights:
                # Add PageRank results to flat insights for terminal compatibility
                cognitive_package["scan"].extend(pagerank_insights)
                cognitive_package["_flat_insights"].extend(pagerank_insights)

            # Populate _flat_insights for backward compatibility
            for k in ["baseline", "telemetry", "scan", "evolution"]:
                cognitive_package["_flat_insights"].extend(cognitive_package[k])

        except Exception as e:
             logger.error("Error during background analysis", exc_info=True)
             cognitive_package["error"] = f"ANALYSIS_ERROR: A_DISRUPTION_OCCURRED"

        return cognitive_package

    def _enrich_nodes_from_network(self, nodes):
        """外部元数据补充协议 (External Metadata Enrichment Protocol)"""
        # API access explicitly blocked in zero-entropy physical separation model
        logger.info("[ReasoningEngine] Metadata Enrichment skipped: External network requests are strictly forbidden.")

    def _generate_status(self, stats):
        """生成系统度量报告 (Generates a system metrics report based on graph stats)"""
        nodes = stats.get('entities', 0)
        edges = stats.get('relations', 0)
        mean_weight = stats.get('density')
        weight_value = f"{mean_weight:.2f}" if mean_weight is not None else "NOT_MEASURED"
        return f"SYSTEM_STATUS: ONLINE\nNODES: {nodes}\nEDGES: {edges}\nMEAN_NODE_WEIGHT: {weight_value}"

    def _find_sparse_nodes(self):
        """低频节点检索 (Find nodes with exactly 1 connection)
        Filter out specific internal code structure references so we don't try to query Wikipedia
        for 'APIResponse' or other programmatic nodes.
        """
        sql = '''
            SELECT e.name
            FROM entities e
            JOIN (
                SELECT source AS id FROM relations
                UNION ALL
                SELECT target AS id FROM relations
            ) r ON e.id = r.id
            WHERE e.type NOT IN ('code_file', 'code_class', 'code_function')
            GROUP BY e.id
            HAVING COUNT(r.id) = 1
            LIMIT 3
        '''
        results = self._query(sql)
        return [f"'{row[0]}'" for row in results] if results else []

    def _awaken_pagerank(self):
        """
        零拷贝多核并行 PageRank (Zero-Copy Multi-Core PageRank via Shared Memory).
        将邻接表压平为字节流，使用 ProcessPoolExecutor 和 shared_memory 撕裂 GIL 限制。
        """
        import struct
        import math
        from multiprocessing import shared_memory
        import concurrent.futures

        try:
            relations = self._query('''
                SELECT r.source, r.target
                FROM relations r
                JOIN entities e1 ON r.source = e1.id
                JOIN entities e2 ON r.target = e2.id
                WHERE e1.type NOT IN ('code_file', 'code_class', 'code_function')
                  AND e2.type NOT IN ('code_file', 'code_class', 'code_function')
            ''')
            if not relations:
                return []

            # 1. 内存压平 (Memory Flattening)
            all_nodes = set()
            out_degree = {}
            in_links = {}

            for src, dst in relations:
                all_nodes.add(src)
                all_nodes.add(dst)
                out_degree[src] = out_degree.get(src, 0) + 1
                if dst not in in_links:
                    in_links[dst] = []
                in_links[dst].append(src)

            nodes_list = list(all_nodes)
            node_to_idx = {n: i for i, n in enumerate(nodes_list)}
            N = len(nodes_list)
            if N == 0:
                return []

            # 序列化为字节流 (Serialize to bytes)
            # Layout: [N (4 bytes)] + [out_degrees (N * 4 bytes)] + [ranks (N * 8 bytes)] + [new_ranks (N * 8 bytes)]
            # Then edge lists... but to keep it simple and robust for this demo without full pointer arithmetic,
            # we will serialize the core arrays to shared memory and pass the in_links_idx as regular arguments to processes.
            # In a full singularity, everything would be mapped.
            out_deg_arr = [out_degree.get(n, 0) for n in nodes_list]

            in_links_idx = [[] for _ in range(N)]
            for n, parents in in_links.items():
                target_idx = node_to_idx[n]
                for p in parents:
                    in_links_idx[target_idx].append(node_to_idx[p])

            # Calculate shared memory size
            # ranks: N * 8 bytes (double)
            # We use two buffers for ping-pong ranks during iterations
            mem_size = N * 8 * 2

            try:
                shm = shared_memory.SharedMemory(create=True, size=mem_size)
            except FileExistsError:
                # Fallback if somehow left over
                return ["EMERGENCE_ERROR: Shared memory conflict. Try again later."]

            try:
                # Initialize ranks to 1.0 in buffer 0
                buf = shm.buf
                for i in range(N):
                    struct.pack_into('d', buf, i * 8, 1.0)
                    struct.pack_into('d', buf, mem_size // 2 + i * 8, 0.0)

                damping_factor = 0.85
                iterations = 15

                # Number of workers
                workers = min(os.cpu_count() or 4, 8)
                chunk_size = math.ceil(N / workers)
                chunks = [(i * chunk_size, min((i + 1) * chunk_size, N)) for i in range(workers) if i * chunk_size < N]

                for step in range(iterations):
                    read_offset = 0 if step % 2 == 0 else mem_size // 2
                    write_offset = mem_size // 2 if step % 2 == 0 else 0
                    base_rank = 1.0 - damping_factor

                    with concurrent.futures.ProcessPoolExecutor(max_workers=workers) as executor:
                        futures = []
                        for start, end in chunks:
                            futures.append(executor.submit(
                                _compute_pagerank_chunk,
                                start, end, shm.name, mem_size, read_offset, write_offset, N, in_links_idx, out_deg_arr, base_rank, damping_factor
                            ))
                        # Wait implicitly captures exceptions
                        concurrent.futures.wait(futures)

                # Read final ranks
                final_offset = write_offset
                ranks = [struct.unpack_from('d', buf, final_offset + i * 8)[0] for i in range(N)]
            finally:
                # 严密的闭环回收，杜绝孤儿共享内存段 (Orphan Memory Segments)
                try:
                    shm.close()
                except Exception:
                    pass
                try:
                    shm.unlink()
                except Exception:
                    pass

            # 更新回数据库 (Write back to database)
            cursor = self.cortex.conn.cursor()
            cursor.execute("SAVEPOINT pagerank_update")

            results = []
            for i, r in enumerate(ranks):
                results.append((r, nodes_list[i]))

            top_nodes = sorted(results, key=lambda x: x[0], reverse=True)[:3]

            for weight, node in results:
                cursor.execute('UPDATE entities SET weight = weight * 0.5 + ? WHERE id = ?', (weight, node))

            self.cortex.conn.commit()

            top_names = self._format_pagerank_top_nodes(top_nodes)

            return [f"PAGERANK_EMERGENCE: TOP_CONCEPTS_DISCOVERED_{'_'.join(top_names)}"]
        except Exception as e:
            logger.error(f"Error during PageRank calculation: {e}", exc_info=True)
            return [f"PAGERANK_EMERGENCE: ERROR_CALCULATING_PAGERANK"]

    def _format_pagerank_top_nodes(self, top_nodes):
        """Keep graph identity visible when display names are identical."""
        labels = []
        for weight, node_id in top_nodes:
            row = self.cortex.conn.execute(
                "SELECT name FROM entities WHERE id = ?", (node_id,)
            ).fetchone()
            name = row[0] if row else node_id
            labels.append(f"{name} (id={node_id})_{weight:.2f}")
        return labels

    def _query(self, sql):
        try:
            return self.cortex.conn.cursor().execute(sql).fetchall()
        except Exception as e:
            logger.error(f"Error executing reasoning query: {sql}", exc_info=True)
            return []
