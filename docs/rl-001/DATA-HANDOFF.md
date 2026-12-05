# GitHub 协作与批量数据交接 v1

## 建议先用的流程

1. **GitHub Issue 分派与验收。** 一包一 Issue，用 WP 编号和验收清单；写目标 baseline_id、执行者、复核人及完成标准。不公开贴原始回放、私有路径、身份信息、测试宿主或密钥。
2. **GitHub PR 交代码和规范。** 每份 PR 关联 Issue，贴变更摘要、环境版本和校验结果。不把数据目录混进代码历史。公开仓库只放可公开的代码／文档／脱敏摘要。
3. **单一共享目录收结果。** 在授权的私有 SharePoint、OneDrive 或团队存储集中收包：执行者本机生成一个 `run_id.zip`，一次上传，回 Issue 填 run_id、baseline_id、SHA-256、摘要和授权链接。收集端批量读取总目录，不逐个找人或逐个传单文件。若需要「只能交、不能看别人」且组织允许，可用 [Microsoft Request Files](https://support.microsoft.com/en-us/onedrive/create-a-file-request)；否则用具名访问的共享文件夹。公开 Issue 不放持链接即能访问的私有文件链接。
4. **后续自动化只先做校验。** 在有权限的协作环境，用手动 [GitHub Actions](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) 检查批次结构、基线及文件校验和；保留短期 [Artifacts](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts) 供复核，长期原始归档仍由团队存储管理。Actions 不等于能直接上传任意本地目录；能在 Actions 运行的任务才由工作流产出 artifacts，含本地本体的数据先走私有收集。不要把个人 Mac 当公开 PR 的自托管 Runner。不自动跑昂贵全量或训练。

## 一批只上传一个 ZIP

```text
run_id/
  manifest.json      # 基线、环境、脚本、配置与原始证据哈希
  raw/               # 原始证据不改不覆盖；按权限保存
  decisions.jsonl    # 一行一个实际观察到的决策窗口
  cases.csv          # 一行一个用例结论；可引用同一个窗口
  training.jsonl     # 仅训练任务需要，必须能回到证据
```

合作者可各用原有脚本，交付时把结果映射到同一 schema。集中适配器读取原始资料，不强迫旧档重跑。第一轮试合并三份现有样本，通过后再要求所有人按模板收包。

| 文件 | v1 最少内容 |
| --- | --- |
| manifest.json | schema_version、baseline_id、run_id、扩展／本体／脚本和用例表版本或指纹、模式与规则版、开关、种子、源文件及 SHA-256 |
| decisions.jsonl | session/match、window、行动者、决策层、候选、推荐、提交、接纳、回退、实际动作和来源、结算、原始文件定位 |
| cases.csv | case_id、预期、实际、结果、关联窗口、证据索引；结果区分通过／行为失配／证据不足／技术失败 |
| training.jsonl | 原始证据定位、动作归因、准入与排除原因、奖励来源、整局分区。未接纳的推荐不能冒领实际动作的奖励。 |

测试类型与真实决策来源是两列。未知用 `unknown`；不得把夹具强制、原生回退或托管写成扩展实际执行。优先用 sessionId + actorId + transactionId 去重；缺可靠事务号时用原文件哈希加 JSON 指针或行号。一个原始窗口可以被多个用例引用，不能在数据合并时当作多手。

## 收件校验状态

- `accepted`：版本组合一致、文件完整、哈希匹配、可回查证据。
- `quarantine`：来源未知、基线不符、证据缺失等，保留但不并入验收或训练。
- `rejected`：包损坏、内容冲突或越权数据。报告原因，不覆盖已验批次。
