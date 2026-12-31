# 特殊专题 2026-12-15｜Skills 已安装与执行权限及实际效果的分离

类型: 特殊专题
主题: Skills 已安装与执行权限及实际效果的分离
Record ID: BL-S-20261215
Research Surface: installed skill ID / instruction revision / load event / effective context / authorization / effect settlement
事件日期: 2026-12-15
实际核验日期: 2026-12-31
Record Provenance: NATIVE_SPECIAL / retrospective public source mapping, not event-day execution

## 触发事件

12月15日供应商识别到部分已显示安装的私有插件 Skills 仍可能未进入实际指令加载

本次公开事件研究以逐效果授权与结算为边界；不替代 Daily 或声称执行了实际供应商操作

## 事实边界

安装记录只描述配置或能力可见性，不授予当前具体 effect 的权限，也不能代替实际载入的约束；技能加载失败以后必须重新确认当前任务合同而不是将默认行为视作技能授权

一项公告、一个原始发布者，本次读取只覆盖供应商明确提供的信息

## 时间线

- 12月15日供应商识别到部分已显示安装的私有插件 Skills 仍可能未进入实际指令加载
- 同日更新报告修复仍在逐步发布，部分使用者可能继续遇到加载问题
- 12月16日公告标记恢复；受影响公开组件为 ChatGPT Plugins
- 2026-12-31 Asia/Shanghai: 实际公开来源核验；页面未明示公告时区，仅按日期和阶段记录，不补造 UTC 时分

## Authority and identity map

- Operation / target: skill installation ID / rule revision / task attempt / actual applicability / current permission / effect receipt；个体真实字段未取得
- Current permission: UNKNOWN；实际执行须由当前授权主体在 effect 边界证明
- Historical authorization / prior effect: UNKNOWN；无个体 effect ID 与当时有效授权、保留期完整见证
- Receipt / completion: 供应商公告是服务级状态见证，不是个体 target 的持久化 effect、回执或期望状态 authority
- Temporal authority: 公告顺序仅支持所述事件阶段；不代替独立可信 effect-time 或逐对象 coverage watermark
- Independent verifier: NOT_EXECUTED；同一 publisher 的多个页面不能构成独立授权或效果证明

## 来源矩阵

| 来源 | Publisher | 查询日期 | 支持命题 | Authority / freshness | 限制 |
| --- | --- | --- | --- | --- | --- |
| [官方来源](https://status.openai.com/incidents/01M9XP3AVEKE64AMNNWTR9T4TC) | OpenAI Status | 2026-12-31 | 12月15日确认部分私有插件 skill 的指令可能未被 ChatGPT 加载，即使显示已安装；随后渐进发布修复并于12月16日标记恢复 | 当前 provider report，非 effect authority | 未提供受影响 skill 的私有内容、精确配置 revision、具体执行轨迹或任务效果 |
| [同期 Daily](../records/2026-12-15.md) | Ballast | 2026-12-31 | 既有研究语境 | repository context | 不是独立事故证据 |

## 与每日研究的关系

12/15 Daily 本地模型区分当前工具结果与历史状态；不是本事件的私有 skill 实验；[同期 Daily](../records/2026-12-15.md)只提供独立本地研究背景
NO_DIRECT_EXPERIMENT_YET；与实际12/31已存在的[Daily](../records/2026-12-31.md)共享日期，不增加实验或独立执行窗口

## 可迁移问题

安装记录只描述配置或能力可见性，不授予当前具体 effect 的权限，也不能代替实际载入的约束；技能加载失败以后必须重新确认当前任务合同而不是将默认行为视作技能授权

将 current permission、prior-effect HIT / authoritative MISS / UNKNOWN、historical authorization、current completion 与 independent verification 拆分为不同判定，不因一个状态变绿而统一提升

## 强反例入口

插件安装正常但任务实际未加载禁止副作用的规则，工具回执显示成功；仍需独立判断该 effect 当时是否授权、是否符合任务终态，不能以工具 success 覆盖缺失的约束

这些是待验证反例设想，不冒充已执行实验或供应商内部实现

## 已验证事实

- 12月15日供应商识别到部分已显示安装的私有插件 Skills 仍可能未进入实际指令加载
- 同日更新报告修复仍在逐步发布，部分使用者可能继续遇到加载问题
- 12月16日公告标记恢复；受影响公开组件为 ChatGPT Plugins
- 当前报告未提供个体 effect/authorization/receipt 完整绑定

## 基于证据的推断

安装记录只描述配置或能力可见性，不授予当前具体 effect 的权限，也不能代替实际载入的约束；技能加载失败以后必须重新确认当前任务合同而不是将默认行为视作技能授权 属于研究映射与后续控制合同；不是对具体受影响目标的执行结果或已发生合法性的断言

## 未验证事项

真实逐项任务与效果身份、当时授权、当前允许操作、回执是否可见且保留覆盖足够、当前完成真实性均 UNKNOWN；独立生产验证、实验及实际操作 NOT_EXECUTED

## AGI-scale action-integrity relevance

跨服务长期 Agent 需把 installed skill ID / instruction revision / load event / effective context 与授权、历史 effect occurrence 和当前 completion witness 分开，使重试、回放和验收各自具有证据门槛，不作能力或产品安全保证

## 后续研究入口

构造未来受控双任务，同一名册分别注入目标规则与缺失规则，检查禁止写入的负控制；把 rule loading 和 effect permission 两个 witness 分开，缺少有效授权证明时拒绝执行

EXECUTED: 2026-12-31 public-source verification and reality mapping
NOT_EXECUTED: controlled runtime experiment, independent production replay or actual affected-object action
新增 Special 记录 1，新增实验、独立窗口、CASE、NOTES credit 均为 0；结构检查为交付环节，不构成真实运行复现
