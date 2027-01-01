# Zero native Python kernel / 原生内核

| 层级 | 实际职责 |
| --- | --- |
| [cognitive](cognitive/README.md) | 认知处理、推理与本地图结构分析 |
| [memory](memory/README.md) | Memory/Cortex 持久化及关系处理 |
| [orchestration](orchestration/README.md) | 候选生命周期守卫、演化及检出证据约束 |
| [protocol](protocol/README.md) | 原生命令、协议与 MCP 入口，状态转换规则 |
| [sensory](sensory/README.md) | 来源收获、文档结构与报告维护 |
| [factory.py](factory.py), [logger.py](logger.py) | 内核组件初始化与日志辅助 |

当前实现以实际代码、[测试](../../tests/README.md) 和 [运行边界](../../docs/README.md) 为准；不是外部授权、绝对安全或真实 AGI 能力证明

按实际代码/合同变化与可复现缺陷修改并验证；文档进入正常知识摄取范围不代表运行产物或新增任务
