# 测试包下载来源和验证状态

## 现在可以下载的两份官方基础包

| 组件 | 版本与官方来源 | 已验证 ZIP SHA-256 |
| --- | --- | --- |
| 游戏本体基础包 | [无名杀 v1.11.5.2 Release](https://github.com/libnoname/noname/releases/tag/v1.11.5.2) 中的 [noname.core.zip](https://github.com/libnoname/noname/releases/download/v1.11.5.2/noname.core.zip) | `4cab34ed6736aa25bdae615ce7a2acfa18bd30e1a2ac0dce924a395726360dc5` |
| 测试扩展基础包 | [FlyBird_AI v4.4.4 Release](https://github.com/WeiqiaoCode/FlyBird_AI/releases/tag/v4.4.4) 中的 [wuming_ai_v4.4.4.zip](https://github.com/WeiqiaoCode/FlyBird_AI/releases/download/v4.4.4/wuming_ai_v4.4.4.zip) | `7e191a9a8ecbfd3a9e143ee99d3c9115e4ac9151eb7ca31ca5987030e18e3c3e` |

两个 ZIP 均已实际下载并与公开的 SHA-256 核对。这里的文件是**上游／历史公开基础包**，不是项目当前本地验收快照。两者不能直接作为 `identity8-standard-local-manual-7ai-v1` 的正式签收环境。

## 为什么还不能签收

- 游戏本体的 `noname.js` 与现有测试本体匹配，但上游 `mode/identity.js` 不匹配。现有测试本体含本地修复，需找齐差异并用相同范围重新比对。上游代码许可见 [LICENSE](https://github.com/libnoname/noname/blob/v1.11.5.2/LICENSE)；这不能替代对额外字体、音频和图片等素材的核对。
- FlyBird_AI 上一公开包的 `extension.js` 和决策引擎都与当前工作快照不同，不能因为都叫 4.4.4 就视为相同。扩展的完整发布清单还要覆盖实际运行中引用的权重、静态文件和依赖。
- 不上传整个开发目录。只发新生成、审核通过的文件；旧交付件、浏览器配置、数据、个人存档和原始对局不进仓库。

## 发布检查

- [ ] 逐文件比较基础包和本地验收快照；确定源代码差异、运行所需资源及其分发依据。若分发补丁，明确适用的基础 ZIP 校验值和差异范围。
- [ ] 测试扩展与宿主分别保留清单。其中宿主可采用官网基础包 + 已审查差异补丁，不必重复分发资源。
- [ ] 用干净目录复核扩展加载及八人标准身份场，分别记录托管自动回归与真人手动，未实测不得记通过。
- [ ] 最终给协作者一个页面，列清各下载链接、版本和完整校验值；有权分发的大包可用 Release 附件。不要把安装包提交到 Git 历史。

## 当前本地验收：v3

- 完整测试 ZIP 为 **FlyBird8-v3.zip**，SHA-256 `7e6199fb7a5bba7dc67d8d438440aa03c6a7c8729b279831c64807fafcd4b74f`。只用于已获准的本地测试；公开 PR 不包含游戏、扩展二进制资源、权重或该 ZIP。
- v2 在浏览器启动时缺少宿主只读文件接口；v3 只调整启动器及清单。Mac 上从 v3 成品全新解压，1,463 项清单文件通过，浏览器进入八人标准身份（1 主、2 忠、4 反、1 内），只载入无名 AI。
- 定向用例确认：本机在非托管状态下，由测试驱动点击界面触发真实出牌及伤害，审计来源为玩家输入；另一 AI 席位的事务与实际用牌匹配并由宿主完成该用牌事件。这是两个窗口的实测，不等于真人亲手验收、整局通过或所有响应路径验收。
- Windows 入口已准备，Windows 实机待验收。可选写盘路径与离线测试中被拦截的远程模型请求不计为已验收。先分发自制启动与校验工具；完整包须满足许可和平台验收条件。

### 已上传的测试工具

见 [test-kit/README.txt](test-kit/README.txt)：六个启动、校验、配置和说明文件，与本次 Mac 实测使用版本一致。**单独下载工具不能启动游戏**：仍需要已获准的测试包中的游戏目录与对应 `files.json`。完整组合包仅在本地保留，未上传。Windows 实机仍待验。
