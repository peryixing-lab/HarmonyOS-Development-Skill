# 来源与目录

## 华为官方文档检索

[检索指南](official-docs/GUIDE.md)与[命令行入口](../scripts/official-docs.mjs)使用华为的[开发者知识 MCP](https://developer.huawei.com/consumer/cn/doc/start/hosknowledgemcp-0000002664603963/) 检索文档并按 ID 读取原文。[服务说明](https://developer.huawei.com/consumer/cn/market/prod-detail/cd9d398777f24216949f67d05c363894)列出了覆盖范围与同步时延。在线文档在查询时获取，引用以返回的华为官网链接为准。本地结果另标注 SDK、DevEco、[组件实践索引](design-to-arkui/references/capabilities/hmos-d2a-arkui-component-best-practices/references/component-practice-index.json)及[错误码卡片](arkts-arkui-coding/references/quick-apis/18-error-code.md)。

## OpenHarmony 离线知识

[`openharmony-knowledge/`](openharmony-knowledge/) 包含 28 篇中文文档，涵盖 ArkUI Navigation、状态管理、Window、Ability、网络、权限、文件、日志等主题。包内保留了原文和代码示例，调整了链接目标及节选说明。能在包内找到的文件和小节使用相对链接，未收录的文档、小节及图片指向 OpenHarmony 在 GitHub 上的同一提交，需要联网访问。

[知识索引](openharmony-knowledge/index.json) 中的 `sourceUrl` 保留 Gitee 原始地址，`sourceSha` 固定上游版本。`bytes` 和 `sha256` 对应当前随包文件，`beforeLinkRewriteSha256` 记录改写链接前的随包文件哈希。对于节选文档，该值对应节选版本，`originalBytes` 对应上游完整文件的大小。

文档归属于 OpenHarmony Project Contributors，适用 CC BY 4.0。标注为节选的文档保留所选小节。[OpenHarmony 文档仓库](https://gitee.com/openharmony/docs) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## 专题指南

- [HarmonyOS 开发手册](harmonyos-development-handbook/harmonyos-development/GUIDE.md) 收录开发资料、参考文件、示例、配方和分发范本，沿用原项目的 MIT 许可。[DengShiyingA/harmonyos-ai-skill](https://github.com/DengShiyingA/harmonyos-ai-skill) · [MIT 许可证](harmonyos-development-handbook/LICENSE)
- [ArkTS/ArkUI 编码](arkts-arkui-coding/GUIDE.md) 提供语法限制、API 和规则卡片。
- [沉浸光感与窗口沉浸](immersive-light-effect-development/GUIDE.md) 内置 HDS 与 ArkUI 材质、[元服务接入与胶囊避让](immersive-light-effect-development/references/atomic-service.md)、窗口适配、验收清单、[官方来源索引](immersive-light-effect-development/references/sources.md)、[只读审计脚本](immersive-light-effect-development/scripts/audit_hds_effects.py) 和 [回归测试](immersive-light-effect-development/tests/test_audit_hds_effects.py)。取自 [peryixing-lab/Immersive-Light-Effect-Development-Skill 的 411443a 版本](https://github.com/peryixing-lab/Immersive-Light-Effect-Development-Skill/tree/411443a485b796eaa6a1cd7e7b588776991c424d)，入口已适配本包目录。本包中的沉浸光感专题现采用 [MITNC-1.0](immersive-light-effect-development/LICENSE)。
- [设计稿转 ArkUI](design-to-arkui/GUIDE.md) 提供 Pixso、Figma、MasterGo 工作流及配套脚本。
- [DevEco CLI 工作流](deveco-cli-workflows/GUIDE.md) 提供工程、编译、签名、部署、设备和日志命令。
- [故障日志分析](fault-log-analysis/GUIDE.md) 收录 AppFreeze、CppCrash、JSCrash 分诊、[非崩溃型白屏检查](fault-log-analysis/references/white-screen/analyzer.md) 和报告工具。
- [ArkTS 崩溃调试](arkts-crash-debugging/GUIDE.md) 收录运行异常知识和日志解析脚本。
- [AppAnalyzer 验证](app-quality-verification/GUIDE.md) 收录应用和元服务体检流程。
- [DeepLink UI 验证](deeplink-ui-verification/GUIDE.md) 收录临时路由、部署、验证和恢复流程。

各专题随附的许可、署名和版本信息保留在相应目录。参阅专题时，从各自的 `GUIDE.md` 进入。

## DevEco 内置技能对照

本包按专题合并 `deveco-builtin-skills` 中的资料，沿用统一的 `SKILL.md` 入口。原目录名与包内路径的对应关系如下。

| DevEco 内置技能 | 包内专题 | 合并范围 |
|---|---|---|
| `deveco-cli` | [DevEco CLI](deveco-cli-workflows/GUIDE.md) | 吸收 1.3.9 指南的内置 ArkTS 检查方式，保留兼容旧 CLI 的说明 |
| `hmos-arkui-develop-skill` | [ArkTS/ArkUI 编码](arkts-arkui-coding/GUIDE.md) | 复用已有 API 和规则卡片，保留入口注册、导航栈和错误码链接修正 |
| `hmos-design-to-arkts` | [设计稿转 ArkUI](design-to-arkui/GUIDE.md) | 合并 Pixso 字符串转义与媒体资源名处理，保留 Figma、MasterGo 和组件校验 |
| `hmos-dfx-analyzer` | [故障分析](fault-log-analysis/GUIDE.md) | 合入 Huawei Reliability Technology Lab 版本 1.0.0 的症状取证、白屏分析、符号化和报告改进。采集与解析复用 [ArkTS 崩溃调试脚本](arkts-crash-debugging/scripts/) |
