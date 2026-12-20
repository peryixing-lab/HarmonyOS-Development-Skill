<p align="center">
  <img src="./docs/banner.png" alt="HarmonyOS Development Skill" width="100%" />
</p>

<h1 align="center">HarmonyOS Development Skill</h1>

<p align="center">
  <a href="https://github.com/peryixing-lab/HarmonyOS-Development-Skill/actions/workflows/validate.yml"><img src="https://github.com/peryixing-lab/HarmonyOS-Development-Skill/actions/workflows/validate.yml/badge.svg?branch=main" alt="Validate skill" /></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/Agent_Skill-HarmonyOS_NEXT-6750A4" alt="HarmonyOS NEXT Agent Skill" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MITNC--1.0-blue" alt="MITNC-1.0" /></a>
</p>

<p align="center">
  <strong>简体中文</strong> · <a href="README.en.md">English</a>
</p>

<p align="center">
  <a href="#安装到编程-agent">安装</a> ·
  <a href="#更新技能"><strong>更新已有安装</strong></a> ·
  <a href="#验证安装">验证</a> ·
  <a href="#使用示例">使用示例</a> ·
  <a href="#命令行工具">命令行工具</a>
</p>

让编程 Agent 在写 ArkTS 和 ArkUI 前核对工程 SDK 与华为官方文档，遇到编译错误或白屏时定位到具体文件。一个 [Skill 入口](SKILL.md) 覆盖 HarmonyOS NEXT 应用和元服务，已内置沉浸光感、DevEco 工作流和 28 篇 OpenHarmony 离线资料。

## 安装到编程 Agent

使用 Node.js 22.20+ 和 Git。选择一种安装范围，按提示选择客户端。所有鸿蒙工程共用时，执行全局安装。

```bash
npx skills add peryixing-lab/HarmonyOS-Development-Skill -g
```

只在一个项目使用时，在鸿蒙工程根目录执行项目安装。

```bash
npx skills add peryixing-lab/HarmonyOS-Development-Skill -p
```

可在命令末尾加 `-a codex` 或 `-a claude-code` 指定客户端。更多方式见 [DevEco Code](docs/installation.md#deveco-code) · [WorkBuddy](docs/installation.md#腾讯-workbuddy) · [客户端目录与手动安装](docs/installation.md)。

## 更新技能

按最初的安装方式更新。若改过技能包内的文件，先备份改动。使用 [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 时，以下命令只更新 `harmonyos-development-skill`。全局和项目均有副本时，先确认 Agent 正在读取哪个目录。

**全局安装**（安装时用了 `-g`）

```bash
npx skills update harmonyos-development-skill -g
```

**项目安装**（在含 `skills-lock.json` 的工程根目录执行）

```bash
npx skills update harmonyos-development-skill -p
```

如需先检查更新，将对应命令的 `update` 换成 `check`。项目通过 Git 共享技能时，请同步更新后的 `skills-lock.json`，以及已经纳入版本管理的技能文件。

| 其他安装方式 | 更新操作 |
| --- | --- |
| Git 克隆 | 进入技能仓库目录，用 `git status --short` 检查本地改动。确认在跟踪 `origin/main` 的 `main` 分支且工作区干净后，运行 `git pull --ff-only`。 |
| ZIP 或手动复制 | 下载[最新 ZIP](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/archive/refs/heads/main.zip)，把旧目录移到技能搜索路径之外，再将完整新版放回原位置。保留同级的 `SKILL.md`、`references/` 和 `scripts/`。 |
| WorkBuddy 等图形客户端 | 在原客户端重新导入新版完整技能包，确认启用的是新副本。 |

更新后开启新会话。若 DevEco Code 仍显示旧版，重启客户端。若 CLI 找不到技能，先核对安装范围和原安装方式。只在需要移除时使用 `npx skills remove harmonyos-development-skill`，全局卸载加 `-g`。

## 验证安装

全局安装运行 `npx skills list -g`，项目安装运行 `npx skills list`，确认列表中有 `harmonyos-development-skill`。也可以在新会话中发出只读请求。

> 请使用 harmonyos-development-skill，告诉我加载的 SKILL.md 路径。离线查询 Navigation，给出命中的主题 ID 和原文来源，不修改工程。

预期能看到 `Navigation` 和 OpenHarmony 来源链接。若仍然使用旧版，检查加载路径中是否有 `scripts/official-docs.mjs`，以及工程内是否还有同名副本。

## 使用示例

| 任务 | 可以直接发给 Agent 的请求 |
| --- | --- |
| [官方文档检索](references/official-docs/GUIDE.md) | 查华为官方文档，核对本项目能否使用 `uiMaterial`。给出 SDK 声明位置、起始版本和原文链接。 |
| [ArkTS 与 ArkUI](references/arkts-arkui-coding/GUIDE.md) | 根据 `arkts-no-any-unknown` 的官方规则修复首个编译错误，保留现有状态模型并重新构建。 |
| [沉浸光感](references/immersive-light-effect-development/GUIDE.md) | 用 23 条只读规则检查标题栏材质、悬浮底栏和窗口恢复，按文件与行号列出风险。 |
| [元服务](references/immersive-light-effect-development/references/atomic-service.md) | 保留原导航，检查详情页长标题与菜单胶囊的重叠，并区分 26.0.0 基础材质和 26.0.1 侧栏的版本要求。 |
| [设计稿转 ArkUI](references/design-to-arkui/GUIDE.md) | 读取 Figma、Pixso 或 MasterGo 设计稿，提取布局与交互证据，适配折叠屏并验证构建。 |
| [DevEco 构建](references/deveco-cli-workflows/GUIDE.md) | 定位首个构建失败点，区分依赖、签名和代码问题，给出复验命令。 |
| [应用体检](references/app-quality-verification/GUIDE.md) | 在指定设备上做 UX 检查，列出可复现步骤和对应截图。 |
| [故障分诊](references/fault-log-analysis/GUIDE.md) | 分析 AppFreeze、CppCrash 或 JSCrash 日志。若页面白屏但进程仍在，先检查路由注册和目标页。 |

## 命令行工具

下面的命令在**技能包根目录**执行。工程构建和真机操作所需的软件见[工具链说明](references/toolchains.md)。

### 搜索华为官方文档

[检索脚本](scripts/official-docs.mjs) 先查本机 SDK 和本地资料，再向[华为开发者知识 MCP](https://developer.huawei.com/consumer/cn/doc/start/hosknowledgemcp-0000002664603963/) 发送公开关键词，无需另装 MCP。请勿把私有代码、密钥或完整日志作为搜索词。`error -` 会在本地提取诊断，`--offline` 可关闭在线检索。

```bash
node scripts/official-docs.mjs search uiMaterial 元服务 --limit 3
node scripts/official-docs.mjs error arkts-no-any-unknown
node scripts/official-docs.mjs search Navigation --offline
```

用搜索结果的 `parent` 替换下例中的文档 ID。省略 `--find` 可读取全文。

```bash
node scripts/official-docs.mjs read alliance/document/cn/harmonyos-references/arkts-apis-uimaterial --find isImmersiveMaterialSupported
```

### 查询离线文档

```bash
node scripts/knowledge.mjs catalog
node scripts/knowledge.mjs search Navigation 路由
node scripts/knowledge.mjs read Navigation 1
```

### 审计沉浸光感

把示例路径换成鸿蒙工程目录。省略 `--json` 可查看 Markdown。先核对包类型和 SDK，再按[验收清单](references/immersive-light-effect-development/references/quality-checklist.md)复查告警。

```bash
python3 references/immersive-light-effect-development/scripts/audit_hds_effects.py "/path/to/harmonyos-project" --json
```

## 开发与校验

使用 Python 3.9+、Node.js 22.20+ 和 Bash 运行与 [GitHub Actions](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/actions/workflows/validate.yml) 相同的离线检查。校验覆盖脚本语法、文档链接、离线索引、官方检索、沉浸光感和故障分析，无需安装鸿蒙 SDK 或连接设备。

```bash
python3 scripts/validate.py
```

[技能入口](SKILL.md) · [开发手册](references/harmonyos-development-handbook/harmonyos-development/GUIDE.md) · [专题目录与来源](references/sources.md) · [提交记录](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/commits/main/)

## 许可与致谢

本仓库原创内容采用 [MITNC-1.0](LICENSE)。开发手册来自 [HarmonyOS AI Skill](https://github.com/DengShiyingA/harmonyos-ai-skill)，沉浸光感专题来自 [Immersive Light Effect Development Skill](https://github.com/peryixing-lab/Immersive-Light-Effect-Development-Skill)。[OpenHarmony 文档](https://gitee.com/openharmony/docs) 归 OpenHarmony Project Contributors 所有，按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供，具体版本和节选说明见[知识索引](references/openharmony-knowledge/index.json)。各专题沿用随附的许可和署名。

该许可不向 Anthropic 及第 2 条列明的其他主体授予权利。再分发时须保留版权声明、许可声明和第 2 条。
