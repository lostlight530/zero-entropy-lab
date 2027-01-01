# 原生命令与执行协议 / Kernel protocol

nexus.py、nexus_mcp.py、mcp.py、hive.py 和 transition_contract.py 分别承担原生命令接口、MCP、协作及转换合同；实现与权限边界需单独测试

现行源码：[hive.py](hive.py) · [mcp.py](mcp.py) · [nexus.py](nexus.py) · [nexus_mcp.py](nexus_mcp.py) · [transition_contract.py](transition_contract.py)

本目录是活动源码，不是冻结的早期设计副本；只有实际合同、代码、测试或可复现差异变化才修订，验证入口见 [Kernel](../README.md) 与 [tests](../../../tests/README.md)，不把源码存在等同于实际执行
