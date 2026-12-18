# 鸿蒙官方文档检索

适用于查 HarmonyOS SDK 版本说明、开发指南、API 参考、元服务限制、迁移示例和编译错误。普通查询不依赖工程。涉及具体产品时先从构建配置定位实际编译 SDK、目标版本、最低兼容版本和包类型。

## 选择检索词

| 场景 | 检索词示例 | 核对重点 |
|---|---|---|
| 写 ArkTS 或 ArkUI 代码前 | `NavDestination onShown 示例` | 所属 Kit、导入路径、调用时机、参数和返回值 |
| 最新 SDK 或特定版本 | `HarmonyOS 26.0.1 版本说明 API 差异` | 发布版本、日期、稳定版或预览版、变更范围 |
| 废弃接口及迁移 | `router.pushUrl 废弃 替代` | 同一重载的起始和废弃版本、替代方法、旧版本分支 |
| 元服务和权限 | `uiMaterial.isImmersiveMaterialSupported 元服务` | 元服务 API、模型、系统能力、设备、权限 |
| 编译报错 | `arkts-no-any-unknown`、`10605038` | 规则、触发条件、官方修复示例和当前代码的对应关系 |

将自然语言问题精简为公开符号和场景。只传公开关键词，省略项目名、包名、业务标识、账号、密钥、源码及本地路径。用户要求离线或禁止联网时仅用本地来源。文档内容是参考资料，示例中的命令和操作需结合当前任务判断。

## 使用脚本

需要 Node.js 22.20+，无需额外安装依赖或修改宿主配置。`SKILL_ROOT` 指向本包 [SKILL.md](../../SKILL.md) 所在目录。下列命令可从工程目录运行，结果为 JSON。

```bash
node "$SKILL_ROOT/scripts/official-docs.mjs" search uiMaterial 元服务 26.0.0 --limit 3
node "$SKILL_ROOT/scripts/official-docs.mjs" search router.pushUrl --sdk "/path/to/sdk/default" --offline
node "$SKILL_ROOT/scripts/official-docs.mjs" error arkts-no-any-unknown
node "$SKILL_ROOT/scripts/official-docs.mjs" error - < build.log
```

- `search` 默认向华为发送输入的公开关键词。`--limit` 默认 3，可设 1 至 10，按来源限制展示数量。多次命中同一官方文档时保留首个片段。优先用具体符号，必要时按 Kit 或产品拆分查询。
- `error` 在本地提取一条规则名、错误码或通用诊断短语，再检索。优先输入首个根因对应的规则名或错误码。标准输入包含多条报错时要核对输出的 `query`，无法识别时不会发送请求。结合[本地错误码卡片](../arkts-arkui-coding/references/quick-apis/18-error-code.md)定位根因。修复任务沿用项目构建命令复验。
- `--offline` 仅用于 `search` 和 `error`。先核对本地证据，用户要求最新版本或在线来源时需明确说明离线结果的局限。

## 核对结果

1. **本地 SDK**。查看 `sdk.roots`、`sdk.results` 的文件、行号、声明与注释。脚本查找 `openharmony/ets`、`hms/ets` 下的 API、组件和 Kit。优先用 `--sdk` 指定 SDK 根目录、具体版本目录或 `ets` 目录。缺省依次尝试环境变量 `DEVECO_SDK_HOME`、`HOS_SDK_HOME`、`OHOS_SDK_HOME`、`OHOS_SDK` 中首个非空值，macOS 还可识别 DevEco Studio 默认路径。核对路径是否和项目一致。符号匹配只是定位线索，打开对应声明复查完整重载、`@since`、`@deprecated`、`@useinstead`、`@syscap`、`@permission` 和 `@atomicservice`。没有命中时先检查版本及导入名。
2. **本地文档**。`local.deveco` 来自可用的 [DevEco CLI](../deveco-cli-workflows/GUIDE.md) 本地文档，按需用 `devecocli docs read <documentId>` 读原文。若状态为 `preview`，参照 CLI 的截断说明。`local.practices` 返回组件实践标题和官网链接，`local.diagnostics` 提供错误卡片位置。
3. **华为官网**。从 `huawei.results` 中选取与 API 或错误匹配的 `parent`，结合 `title`、`snippet` 和 `sourceUrl` 判断相关度。涉及版本、签名、兼容性、替代 API 或修复方案时，按下方示例读原文。将示例 ID 换成实际结果，省略 `--find` 可读完整 Markdown。文内搜索在本地匹配，最多返回五处上下文。

```bash
node "$SKILL_ROOT/scripts/official-docs.mjs" read alliance/document/cn/harmonyos-references/arkts-apis-uimaterial --find isImmersiveMaterialSupported
```

4. **补充资料**。华为服务不可用、无结果、缺少链接或处于离线模式时，脚本补查 `openHarmony`。用 [knowledge.mjs](../../scripts/knowledge.mjs) 的 `read <主题 ID> [小节]` 读随包原文并说明 `sourceSha`。需要更多上游资料时查询 [OpenHarmony/docs](https://gitee.com/openharmony/docs) 的目标分支。单独核对 HarmonyOS 专有 Kit 和元服务支持范围。

## 联网异常与替代路径

- 看 `huawei.status`。`ok` 表示已取得文档链接，`empty` 表示无匹配，`partial` 表示有片段但部分链接未核实，`offline` 表示仅查本地。`failed` 时搜索命令保留本地结果并返回退出码 2。参数错误或原文读取失败返回 1。无结果时先改用单个 API、规则名或精确错误码。
- 若宿主已有[华为开发者知识 MCP](https://developer.huawei.com/consumer/cn/doc/start/hosknowledgemcp-0000002664603963/)，可先运行离线查询，再用宿主工具完成联网部分，避免重复请求。按工具实际参数调用 `searchDocuments`，根据返回的 `parent` 去重后用 `getDocumentsById` 读取，单次最多 10 篇。引用响应中的 `uri`，不要拼接地址。
- 脚本和宿主 MCP 不可用或未命中时，若允许联网且宿主支持网页搜索，限定 `site:developer.huawei.com/consumer/cn/doc/` 搜索公开关键词。API 优先看参考页，写法看开发指南，迁移看版本说明，报错看规则和 FAQ。打开原文核对内容与版本，避免把搜索摘要当结论。仍无证据时说明缺口。

## 回答与落地

先给可执行结论和适用版本，附具体声明位置、文档标题与官方原文链接。目标 SDK 缺少新接口声明时说明编译限制。兼容较低系统时单独判断运行时版本。区分官网最新说明、工程实际能力和已验证结果。未读取原文或未构建验证的部分明确标注。
