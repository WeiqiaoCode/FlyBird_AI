# 八人验收包 v3｜来源核对与部分重建

**状态：部分可复现，不能作为可运行整包。** 已实测的 v3 ZIP 不在本仓库。用官方本体、官方扩展及本仓库的原创启动工具，能逐字节重建 1,132 / 1,464 个文件，另有 332 个未补齐。不得把部分重建目录当成完成验收的测试环境。

## 固定输入

- [无名杀 v1.11.5.2 官方基础包](https://github.com/libnoname/noname/releases/download/v1.11.5.2/noname.core.zip)，SHA-256 `4cab34ed6736aa25bdae615ce7a2acfa18bd30e1a2ac0dce924a395726360dc5`。
- [无名 AI v4.4.4 官方基础包](https://github.com/WeiqiaoCode/FlyBird_AI/releases/download/v4.4.4/wuming_ai_v4.4.4.zip)，SHA-256 `7e191a9a8ecbfd3a9e143ee99d3c9115e4ac9151eb7ca31ca5987030e18e3c3e`。
- [已合并的启动与配置工具](../test-kit/README.txt)。
- 参考 v3 ZIP 的 SHA-256：`7e6199fb7a5bba7dc67d8d438440aa03c6a7c8729b279831c64807fafcd4b74f`。该值只用于有权限取得 v3 的人员校验，不代表两个官方 ZIP 与它等价。

## 怎么复跑

把两份官方下载物分别保存为 `core.zip`、`ext.zip`。Python 3 仅用于研发核对，不是普通游戏运行要求。用新目录作为输出，不覆盖既有测试包。

```sh
python3 -B rebuild.py core.zip ext.zip ../test-kit partial
# 有权取得参考 v3 时才跑：
python3 -B compare.py FlyBird8-v3.zip core.zip ext.zip > inventory.jsonl
```

预期：重建器核对输出字节，因已知缺口返回退出码 **2**；这不是启动成功。比较工具的原始清单只留内部，公开 Issue 贴脱敏统计。不重新分发官方素材、模型、私有数据或整个本地目录。

## 缺口与下一步

| 组件 | 可还原 | 未还原 | 下一步 |
| --- | ---: | ---: | --- |
| 本体与依赖 | 850 | 192 | 先追溯 121 个 overlay 文件的构建与许可，再审核其余 71 项。 |
| 扩展 | 276 | 138 | 固定当前可发布源码快照，核对 94 项同路径不同内容及 44 项无同路径文件。 |
| 测试包顶层 | 6 | 2 | 基线确定后重新生成 `audit.json`、`files.json`；不复制旧的环境说明冒充签收。 |

已核验两份身份局修复文件可从官方字节重建；此结果不能代表其余 332 项已补齐。最终签收须先得到可完整重建的包，再分别验证 Mac 和 Windows 的实际八人局。该 PR 不上传完整 ZIP、第三方资源或模型权重。
