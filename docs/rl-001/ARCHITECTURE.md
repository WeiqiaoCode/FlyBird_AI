# 整体逻辑与文件框架

## 运行时主链

```text
宿主 → extension.js → score/index.js → 控制权和事件窗口
     → 行动者可见视图 → 宿主合法候选 → 三类策略评分与排序/规划
     → 提交并核验 → 宿主执行/结算 → 审计、战报和归档
     → [研发侧读取归档] 回归、基准对照、可选训练
```

联机、本机手动或托管、人控替代、行动者不明均不是首包增强对象。AI 评分不能凭空创造一个合法动作。提交、接纳、回退、实出和结算各自独立记载。任何新决策应能关闭、失败时回到既有宿主路径，不重复出牌。

## 三类决策

| 分类 | 负责 | 不负责 |
| --- | --- | --- |
| 通用决策 | 牌和目标价值、资源、合法候选、停手、动作排序 | 写规则、读取全局私有状态 |
| 模式决策 | 身份场公开线索和敌我关系、斗地主阵营与特定阶段、2v2 配合 | 另做第二套执行器，跨模式照搬结论 |
| 武将／技能决策 | 发动时机、成本、目标、联动；可新增技能候选或调整已有候选 | 越过宿主改结算；不以全武将已验收对外承诺 |

三类运行在同一候选与执行链；测试记录可标主层与关联层，不能为每层复制一份原始证据。已有首批三模式联调不是每条技能、每种变体都验收。

## 目录职责：按已审计的 4.4.4 本地快照

| 路径 | 当前职责／处理 |
| --- | --- |
| `extension.js`、`js/` | 宿主入口、配置、启停。保留公开入口。 |
| `score/index.js`、`score/plugins/` | 安装、卸载、装配现有钩子和插件。 |
| `score/decision/`、`score/决策/` | 决策实现与过渡转发并存，不能整目录去重或改名。先确认每个符号的唯一实现。 |
| `score/perception/` | 观察、身份信息以及日志；运行时输入按行动者和窗口隔离。 |
| `score/view/report/` | 战报展示。目标是消费归档或结算通知，不反向依赖决策引擎。 |
| `score/model/train/` | 训练管理、进出数据与验证。将局内只读评分从这里拆开；`score/model/runtime/` 是建议位置，不是现有目录承诺。 |
| `model/`、`shadow/`、`assets/`、`css/` | 保留现有资源路径。待核对实际安装包再排除研发文件。 |
| `tests/` 与独立测试宿主、验收档案 | 研发用。测试宿主与验收档案不属于普通安装所需文件。 |

## 先拆，不搬家

1. 核对 `score/decision/engine/engine.js` 与 `score/view/report/report.js` 之间的静态循环。保持旧 API、归档格式和开关；由展示层在结算后消费结果。
2. 核对 `classicCandidateShadow` 对 `score/model/train/modeTraining.js` 的依赖。把局内只读评分独立，训练保留原接口作为兼容层。
3. 对照真实发布产物，列明运行必需资源、可选诊断、研发文件。发布清单未确认前不改资源位置。

参考设计：[实体牌与目标匹配](https://github.com/YuuLuo/spire-advisor/blob/5ee19efb6a881a64a13aa5c5f99d633559843925/modelib-mod/adapter/SpireNet/SpireNetActionMapper.cs#L268-L305)、[窗口新鲜度检查](https://github.com/YuuLuo/spirenet/blob/192d5c650e8156481db515c67fc5fa182e6c7a13/host/SpireHost.Obs/Protocol/ProtocolServer.cs#L477-L497)、[隐藏信息扰动测试](https://github.com/YuuLuo/spirenet/blob/192d5c650e8156481db515c67fc5fa182e6c7a13/host/SpireHost.Obs/Tests/LeakTests.cs#L29-L62)。借接口和验收机制，不搬辅助 UI、网络服务或训练架构。
