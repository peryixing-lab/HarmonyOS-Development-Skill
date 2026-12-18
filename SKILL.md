---
name: harmonyos-development-skill
description: >-
  开发、迁移、审查或调试 HarmonyOS NEXT 鸿蒙应用和元服务（atomicService）时使用。支持搜索华为鸿蒙官方文档（HarmonyOS documentation）、查询最新 SDK、API 示例、废弃接口替代方案、编译错误码和 OpenHarmony 离线知识。适用于含 build-profile.json5、oh-package.json5 或 .ets 文件的鸿蒙工程，以及没有日志的闪退、白屏、卡死或 ANR 排查。涵盖 ArkTS、ArkUI、Stage 模型、Navigation、状态管理、API 版本和权限、Pixso/Figma/MasterGo 设计转代码、DevEco Studio/CLI、Hvigor、HAP/HAR/HSP、签名部署、HDC、HiLog、JSCrash/CppCrash/AppFreeze、AppAnalyzer 和 DeepLink UI 验证。支持沉浸光感（Immersive Light）、空间化 UI、液态玻璃、HDS 与 ArkUI 系统材质（hdsMaterial、uiMaterial、systemMaterialEffect）、元服务胶囊避让（AtomicServiceBar）、悬浮底栏、Tabs 自适应侧栏、API 26.0.0/26.0.1 兼容、全屏沉浸、安全区与多窗口适配。
---

# HarmonyOS Development Skill

## 开始任务

1. 确定用户要查资料、写代码、验证构建还是分析故障。只读任务从对应索引或日志开始。定位运行时故障时，有日志先提取异常和堆栈；无日志先区分应用退出、进程存活但页面空白、界面无响应。
2. 涉及工程时，从 `build-profile.json5`、`oh-package.json5`、`module.json5` 和现有代码确定工程根目录、模块、产品、项目兼容版本、编译 SDK 和状态管理版本。涉及设备时单独确认实际系统版本和目标设备。
3. 只读下方和任务有关的指南。`SKILL_ROOT` 是当前 `SKILL.md` 所在目录。各指南中的相对路径和脚本变量从该 `GUIDE.md` 所在专题目录解析。执行依赖工程上下文的命令时，从工程根目录用绝对路径调用包内脚本。

## 官方文档搜索

用户要查鸿蒙官网、最新 SDK 或官方示例时，直接按 [官方文档检索指南](references/official-docs/GUIDE.md) 查询，无需工程。写代码前核对拟用 API，迁移时核对废弃项和替代方案，遇到编译错误时用首个有效诊断检索官方说明。

- 用 [检索脚本](scripts/official-docs.mjs) 的 `search` 查公开 API、版本和权限，`error` 查错误码或规则，`read` 按结果中的 `parent` 核实原文。只发送公开关键词，日志用 `error -` 在本地提取诊断。离线任务加 `--offline`。
- 先查目标 SDK 声明和本地文档，再查华为开发者知识 MCP，必要时补查 OpenHarmony。回答注明适用版本、官方原文链接和未核实项。区分目标 SDK 能力与官网最新版本。

## ArkTS、ArkUI 与 API

- 查**工程架构、Stage、系统 Kit、权限、状态、导航、性能、CI 或发布**时，从 [HarmonyOS 开发主题索引](references/harmonyos-development-handbook/harmonyos-development/references/README.md) 查起，再选读 [开发手册](references/harmonyos-development-handbook/harmonyos-development/GUIDE.md) 及例程。
- **编写或修改 `.ets`、TS 转 ArkTS、ArkUI 生码**前，读 [ArkTS/ArkUI 编码指南](references/arkts-arkui-coding/GUIDE.md) 中匹配任务的 [API 卡片](references/arkts-arkui-coding/references/quick-apis/_index.md) 和 [规则卡片](references/arkts-arkui-coding/references/quick-rules/_index.md)。沿用工程已有的 V1 或 V2 状态模型。
- **查 API 签名、兼容版本、系统能力或权限**时，按上方流程核对目标 SDK 的 `.d.ts`、`.d.ets` 与官方文档。查看离线原文用 [OpenHarmony 知识索引](references/openharmony-knowledge/index.json) 和 [`knowledge.mjs`](scripts/knowledge.mjs)。
- **实现、迁移或排查沉浸光感、材质、系统栏及窗口避让**时，优先读 [沉浸光感与窗口沉浸指南](references/immersive-light-effect-development/GUIDE.md)。检查目标产品 `AppScope/app.json5` 的 `app.bundleType`。元服务先按 [元服务接入与胶囊避让](references/immersive-light-effect-development/references/atomic-service.md) 核对 API 范围，普通应用按现有导航选择 HDS 或 ArkUI。审查现有工程时运行 [只读审计脚本](references/immersive-light-effect-development/scripts/audit_hds_effects.py)。通用手册示例与专题不一致时，以目标 SDK 声明和专题列出的官方来源为准。
- **将 Pixso、Figma 或 MasterGo 设计稿转成 ArkUI** 时，按 [设计稿转 ArkUI 指南](references/design-to-arkui/GUIDE.md) 完成来源与工具预检，再选 Fast 或 Full，依次检查设计证据、布局、交互和构建结果。

## 构建、设备与验证

- 用 [DevEco CLI 工作流](references/deveco-cli-workflows/GUIDE.md) **检查、编译、签名、部署、管理设备、查日志或热重载**。环境缺少 `devecocli` 时，按 [工具链说明](references/toolchains.md) 选择工程已有的 Hvigor、ohpm 和 HDC。多设备时先确认并显式指定目标。
- **静态审查和修复编译错误**时，按 [工具链说明](references/toolchains.md) 选择 DevEco Code 内置的 `arkts_check` 或可用的 CLI 检查。只读审查时避免自动修改文件。使用 [ArkTS 审查配方](references/harmonyos-development-handbook/harmonyos-development/recipes/review-arkts-code.md) 和 [构建排查配方](references/harmonyos-development-handbook/harmonyos-development/recipes/debug-build-error.md)。先区分环境、依赖、签名和源码错误，再按文件修复，重新运行相关检查和构建。结论引用退出状态、当前日志和产物。
- 做**应用或元服务体检**时，按 [AppAnalyzer 验证指南](references/app-quality-verification/GUIDE.md) 选择手动 UX、自动遍历或前台功耗，核对真机和模拟器的能力差异，并按 [报告格式](references/app-quality-verification/references/report-format.md) 解读结果。
- **用临时 DeepLink 简化 UI 验证**时，按 [DeepLink UI 验证指南](references/deeplink-ui-verification/GUIDE.md) 保存基线、缩短准备路径、部署验证，再恢复工程和设备上的基线应用并复查。核心业务动作和授权按原流程验证。

## 故障分析

- **页面空白但进程存活**时，先按 [非崩溃型白屏分析](references/fault-log-analysis/references/white-screen/analyzer.md) 检查冷启动、跳转或返回路径。无需先采集崩溃日志。构建通过与页面实际可见分别验证。
- **闪退、白屏后退出、冻屏或无响应且没有日志**时，按 [症状入口与采集流程](references/fault-log-analysis/GUIDE.md#症状入口与采集流程无日志证据时) 核实包名、设备和复现情况，再分诊。不要从症状推断崩溃类型。
- 收到 **AppFreeze、CppCrash 或系统 JSCrash FaultLog** 时，先按 [故障日志分诊指南](references/fault-log-analysis/GUIDE.md) 运行 `scripts/identify_fault_log.py`，再加载 [AppFreeze](references/fault-log-analysis/references/appfreeze/analyzer.md)、[CppCrash](references/fault-log-analysis/references/cppcrash/analyzer.md) 或 [JSCrash](references/fault-log-analysis/references/jscrash/analyzer.md) 专项。
- 排查 **ArkTS/JavaScript 运行异常**时，查 [ArkTS 崩溃调试指南](references/arkts-crash-debugging/GUIDE.md)，按需用 Node.js 解析用户提供的日志或采集设备证据。根据栈帧修复，具备设备条件时复现并验证。
- 安装到其他编程 Agent 见 [README](README.md#安装到编程-agent)，各专题来源与许可见 [来源说明](references/sources.md)。
