import os
import sys
import shutil
import datetime
import logging
import re
from pathlib import Path

# Fix cross-module imports by dynamically appending kernel domains
kernel_root = Path(__file__).resolve().parents[1]
sys.path.append(str(kernel_root))
sys.path.append(str(kernel_root / "memory"))
sys.path.append(str(kernel_root / "cognitive"))
sys.path.append(str(kernel_root / "sensory"))

from cortex import Cortex
try:
    from reason import ReasoningEngine
except ImportError:
    pass

logging.basicConfig(level=logging.INFO, format='[Evolution] %(message)s')

class Evolver:
    def __init__(self, project_root=None):
        # Default to the root of the repo (parent of src/kernel/orchestration)
        self.project_root = project_root or Path(__file__).resolve().parents[3]
        self.kernel_path = self.project_root / "src" / "kernel"
        self.data_path = self.project_root / "data"
        self.memories_path = self.data_path / "memories"
        self.inputs_path = self.data_path / "inputs"

        # Ensure directory structure exists
        self.data_path.mkdir(parents=True, exist_ok=True)
        self.memories_path.mkdir(parents=True, exist_ok=True)
        self.inputs_path.mkdir(parents=True, exist_ok=True)

        self.cortex = Cortex()

    def run_daily_cycle(self):
        logging.info("Starting Daily Evolution Cycle...")

        # 1. Sleep: Metabolize & Decay
        self.cortex.decay_memories()

        # 2. Dream: Incubate Intuitions & Epistemic Curiosity
        intuitions = self._incubate_ideas()

        # 3. Orient: Scan Inputs
        new_inputs = self._scan_inputs()

        # 4. Wake: Generate Strategic Brief
        stats = self.cortex.get_stats()
        orphans = self.cortex.get_orphans()
        self._generate_mission(stats, orphans, new_inputs, intuitions)

        # 5. Archive processed inputs
        self._archive_inputs()

        logging.info("Cycle Complete.")

    def _incubate_ideas(self):
        r = ReasoningEngine(self.project_root)
        insights = r.ponder()
        if not isinstance(insights, dict):
            raise TypeError("ponder result must be a mapping")
        if "error" in insights:
            raise RuntimeError(f"ponder failed: {insights['error']}")
        self._generate_cognitive_report(insights)
        return insights

    def _generate_cognitive_report(self, insights):
        now_utc = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")
        date_prefix = datetime.datetime.now().strftime("%Y%m%d")
        filename = self.memories_path / f"{date_prefix}-cognitive-report.md"

        content = [
            f"# NEXUS CORTEX: Cognitive Report",
            f"",
            f"DATE: {now_utc} (UTC)",
            f""
        ]

        # 1. 状态基线 (Baseline)
        content.append("## 系统状态基线 (System Status Baseline)")
        baseline_items = insights.get("baseline", [])
        if isinstance(baseline_items, list):
            for item in baseline_items:
                content.append(str(item))
        content.append("")

        # 2. 物理层遥测 (Telemetry)
        content.append("## 物理层性能遥测 (Physical Telemetry)")
        telemetry_items = insights.get("telemetry", [])
        if isinstance(telemetry_items, list):
            for item in telemetry_items:
                content.append(str(item))
        content.append("")

        # 3. 认知网络扫描 (Scan)
        content.append("## 认知网络断层扫描 (Cognitive Network Scan)")
        scan_items = insights.get("scan", [])
        if isinstance(scan_items, list):
            for item in scan_items:
                content.append(str(item))
        content.append("")

        # 4. 零熵演化推演 (Evolution)
        content.append("## 零熵演化推演 (Zero-Entropy Evolution Hypothesis)")
        evo_items = insights.get("evolution", [])
        if isinstance(evo_items, list):
            for item in evo_items:
                content.append(str(item))
        content.append("")

        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(content))
        logging.info(f"Cognitive Report generated: {filename}")

    @staticmethod
    def _is_loose_input(path):
        # Root-level navigation and the ingestion contract are not source inputs.
        return (
            path.is_file()
            and path.name.endswith(".md")
            and not path.name.startswith(".")
            and path.name not in {"README.md", "ARCHIVE_AND_HARVESTER.md"}
        )

    def _scan_inputs(self):
        files = []
        if self.inputs_path.exists():
            for f in self.inputs_path.iterdir():
                if self._is_loose_input(f):
                    files.append(f)
        return files

    @staticmethod
    def _move_to_archive(source, destination):
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists():
            if source.read_bytes() != destination.read_bytes():
                raise FileExistsError(f"archive collision: {destination}")
            source.unlink()
            return
        os.replace(source, destination)

    def _archive_inputs(self):
        now = datetime.datetime.now()
        archive_dir = self.inputs_path / "archive" / f"{now.year}" / f"{now.month:02d}"
        archive_dir.mkdir(parents=True, exist_ok=True)

        for f in self.inputs_path.iterdir():
            if self._is_loose_input(f):
                self._move_to_archive(f, archive_dir / f.name)

    def _analyze_file_content(self, filepath):
        """Extract tags from Harvester's analysis block in the MD file."""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                # Try to extract from the new Zero-Entropy Analysis Matrix format
                match = re.search(r'DEPENDENCY_ENTROPY:\s*(.*)', content)
                if match:
                    return match.group(1).strip()
                # Fallback for old formats
                match_old = re.search(r'> \*\*Analysis\*\*: (.*)', content)
                if match_old:
                    return match_old.group(1).strip()
        except Exception as e:
            logging.warning(f"Failed to analyze file {filepath}: {e}", exc_info=True)
        return ""

    def _generate_mission(self, stats, orphans, new_inputs, intuitions):
        # Categorize Intel
        categories = {
            "架构情报 (Architecture)": [],
            "竞品雷达 (Competitors)": [],
            "边缘战备 (Edge AI)": [],
            "其他动态 (General)": []
        }

        arch_triggers = ['nexent', 'astron', 'mcp', 'agent', 'protocol']
        comp_triggers = ['dify', 'langchain', 'openai', 'anthropic']
        edge_triggers = ['mindspore', 'mediapipe', 'litert', 'npu', 'arm', 'quantiz', 'vllm']

        for f in new_inputs:
            fname = f.name.lower()
            tags = self._analyze_file_content(f)
            entry = f"FILE: {f.name}\nANALYSIS: {tags}" if tags else f"FILE: {f.name}"

            if any(t in fname for t in arch_triggers):
                categories["架构情报 (Architecture)"].append(entry)
            elif any(t in fname for t in comp_triggers):
                categories["竞品雷达 (Competitors)"].append(entry)
            elif any(t in fname for t in edge_triggers):
                categories["边缘战备 (Edge AI)"].append(entry)
            else:
                categories["其他动态 (General)"].append(entry)

        # Generate Content
        now = datetime.datetime.now().strftime("%Y-%m-%d")
        content = [
            f"# 每日简报 (Daily Brief)",
            f"DATE: {now}",
            f"ENTROPY: {stats['density']:.4f}",
            f"",
            f"## 系统健康状态 (System Health)",
            f"STATUS: ONLINE",
            f"NODES: {stats['entities']}",
            f"EDGES: {stats['relations']}",
            ""
        ]

        # 【核心修复：抛弃乱序的 _flat_insights，采用结构化的潜意识反馈】
        if isinstance(intuitions, dict):
            content.append("## 潜意识觉醒 (Nightly Cognitive Intuitions)")

            if "baseline" in intuitions and intuitions["baseline"]:
                content.append("BASELINE_METRICS: ACTIVE")
                for item in intuitions["baseline"]:
                    content.append(item)

            if "telemetry" in intuitions and intuitions["telemetry"]:
                content.append("PHYSICAL_TELEMETRY: ACTIVE")
                for item in intuitions["telemetry"]:
                    content.append(item)

            if "scan" in intuitions and intuitions["scan"]:
                content.append("NETWORK_SCAN: ACTIVE")
                for item in intuitions["scan"]:
                    content.append(item)

            if "evolution" in intuitions and intuitions["evolution"]:
                content.append("EVOLUTION_STRATEGY: ACTIVE")
                for item in intuitions["evolution"]:
                    content.append(item)

            content.append("")

        has_intel = False
        for section, items in categories.items():
            if items:
                has_intel = True
                content.append(f"## {section}")
                content.extend(items)
                content.append("")

        if not has_intel:
            content.append("## 虚空监视 (Void Watch)\nECOSYSTEM_MOVEMENTS: NONE\n")

        # Smart Deep Work Suggestion
        suggestion = "System Optimization"
        if categories["架构情报 (Architecture)"]:
            suggestion = "Review Architecture PRs & Protocol Specs"
        elif categories["边缘战备 (Edge AI)"]:
            suggestion = "Edge Inference Benchmarking (vLLM/LiteRT)"
        elif categories["竞品雷达 (Competitors)"]:
            suggestion = "Strategic Analysis of Competitor Updates"

        suggestion_formatted = suggestion.upper().replace(' ', '_').replace('(', '').replace(')', '').replace('/', '_')
        content.append(f"## 深度工作建议 (Deep Work)\nFOCUS: {suggestion_formatted}\nBLOCK_HOURS: 2")

        if orphans:
            content.append("\n## 待处理熵值 (Entropy Targets)")
            for o in orphans:
                content.append(f"TARGET_NAME: {o['name']}\nTARGET_ID: {o['id']}\nWEIGHT: {o['weight']:.2f}")

        # Write to file
        filename = self.memories_path / "MISSION_ACTIVE.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(content))

        logging.info(f"Brief generated: {filename}")