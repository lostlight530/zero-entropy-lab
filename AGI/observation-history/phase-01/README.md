# 第一代观测研究与科研积累 / Phase 01 observation history

## 范围与边界

2026 年 2 月至 12 月 28 日为项目第一代历史范围，本仓真实可见起点为 3 月 13 日，2 月不假造 Zero 记录，封存截止于最后已接受的 12 月 28 日观测，基线为 `d309b30ac1b825c4235f87bc1caba87bc2fd99a4`

研究对象：底层 Agent 技术机制、状态表达、运行基础设施与可复核知识积累

## 历史演进 / Observation evolution

| 时期 | 当期观测对象 | 文件与位置 |
| --- | --- | --- |
| 3 月 13 日起 | Agent 应用框架、模型运行工具与可靠执行相关基础设施；3 月初始 7 个采集目标 | 发布信息和有日期的技术观察，旧 data/inputs legacy 路径 |
| 4 月至 7 月 11 日前 | Agent 框架、推理、服务和模型工具，扩充至 10 个初期固定目标，另有动态发现 | Release 说明、按日期 scan 与版本摘要；不是完整 GitHub 事件流 |
| 7 月 11 日至 12 月 28 日 | protocols、agent-runtime、serving-inference、memory-context-sandbox 四层，最终 39 个登记源 | README、架构、设计、内部机制、决策、规范、变更、迁移、升级及示例；额外包含 memory、MCP、A2A、ACP 等示例路径 |

7 月 11 日是原有历史分界，旧材料现统一位于 [history/sources/legacy](history/sources/legacy/)，之后被替换的版本位于 [history/sources/versioned](history/sources/versioned/)，最终有效快照位于 [history/sources/final-snapshots](history/sources/final-snapshots/)

晚期文件有原文、版本、来源 Blob、变化摘要及有限内容引用等不同表现形式；只观察到被准入并实际改变的文档，不将未采集对象视为无变化，也不以文件数量推断科研价值

### Early retained source paths / 早期实际归档位置

| Legacy 分类与来源目录 | 文件对象 |
| --- | ---: |
| `02-agent-runtime/langchain-ai_langchain` | 40 |
| `02-agent-runtime/openai_openai-python` | 17 |
| `04-complex-agent-systems/iflytek_astron-agent` | 11 |
| `04-complex-agent-systems/langgenius_dify` | 10 |
| `04-complex-agent-systems/modelengine-group_nexent` | 12 |
| `04-complex-agent-systems/ollama_ollama` | 22 |
| `06-serving-inference/vllm-project_vllm` | 16 |
| `07-model-and-training/huggingface_transformers` | 18 |
| `08-tooling-reference/google-ai-edge_mediapipe` | 6 |
| `08-tooling-reference/microsoft_markitdown` | 6 |
| `index.json` | 1 |

这些是现存目录身份和数量，不是上游事件计数；历史目录统一位于 history/sources/legacy，原始路径由映射清单保留。7 月以后按 history/sources/versioned/2026/月/技术层/来源命名空间 保存已替换快照，最终快照位于 history/sources/final-snapshots/技术层/来源命名空间。原文件的版本后缀保留，避免将不同 Blob 合并为同一来源。

## 最后一代来源分类 / Final roster

### protocols (6)

`agentskills/agentskills`, `modelcontextprotocol/modelcontextprotocol`, `modelcontextprotocol/python-sdk`, `a2aproject/A2A`, `a2aproject/a2a-python`, `agentclientprotocol/agent-client-protocol`

### agent-runtime (12)

`openai/openai-agents-python`, `google/adk-python`, `microsoft/agent-framework`, `langchain-ai/langgraph`, `pydantic/pydantic-ai`, `OpenHands/software-agent-sdk`, `QwenLM/Qwen-Agent`, `agentscope-ai/agentscope`, `cloudwego/eino`, `ModelEngine-Group/fit-framework`, `TencentCloudADP/youtu-agent`, `MoonshotAI/kimi-agent-sdk`

### serving-inference (9)

`huggingface/transformers`, `vllm-project/vllm`, `sgl-project/sglang`, `NVIDIA/TensorRT-LLM`, `ggml-org/llama.cpp`, `deepseek-ai/DeepEP`, `deepseek-ai/FlashMLA`, `deepseek-ai/DeepGEMM`, `deepseek-ai/3FS`

### memory-context-sandbox (12)

`modelcontextprotocol/servers`, `huggingface/smolagents`, `stanfordnlp/dspy`, `run-llama/llama_index`, `deepset-ai/haystack`, `mem0ai/mem0`, `MiniMax-AI/Mini-Agent`, `zai-org/Open-AutoGLM`, `stepfun-ai/StepDeepResearch`, `OpenSPG/KAG`, `TencentCloud/TencentDB-Agent-Memory`, `volcengine/verl`

Zero 的四类源在末期共享文件级路径白名单，同时分别保留来源分类、路径和版本身份；旧分类中的存储、运行基础设施等真实对象按原历史身份保留，不事后重分类

[最终来源配置](history/configuration/source-profiles.json) · [最终来源状态](history/configuration/harvester-state.json)

## 最终成果 / Consolidated results

| 成果 | 范围 |
| --- | --- |
| 来源历史 | 980 个旧 archive 文件对象，278 份最终有效快照 |
| 知识账本 | 11 份最后的规范实体与关系 JSONL，原始字节、关系身份、域内哈希链完整保留 |
| 记忆成果 | 466 份原有文件，日期记录按实际类型汇编，当前任务及累计账本按原始身份保留 |
| 历史知识 | 7 月原始封存账本、清单及旧快照保留在历史知识区域 |

[最终知识账本](results/knowledge/) · [记忆汇编](results/memory/) · [历史知识](history/knowledge/) · [完整映射清单](MANIFEST.json)

按日期汇编后的原始记录仍具有独立身份，每条原始记录的 byte_offset、byte_length、SHA-256 与原 Git Blob 位于 MANIFEST，可从汇编逐字节重建；未汇编的材料直接保留原始字节

## 阶段承接 / Phase transition

第一代历史停止参与活动摄取与知识投影，既有原生内部知识仍是后续积累的基础，新的观测来源须独立准入，不使用旧来源名称推断新的科研范围，不将旧的指标与第二代新增内容混计

This archive records the observed evolution of source objects, selected document paths and accumulated research outputs, not a claim that every registered source was observed in every period. Original historical bytes are reversible from the manifest, and the final ledger remains a distinct cumulative research artifact. Phase 02 observations require independently approved sources.
