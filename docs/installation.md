# 按客户端安装

[返回首页](../README.md) · [更新已有安装](../README.md#更新技能) · [English](installation.en.md)

选择一种安装方式，保留同一目录下的 `SKILL.md`、`references/` 和 `scripts/`。下面用 [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 指定客户端安装。

```bash
npx skills add peryixing-lab/HarmonyOS-Development-Skill -g -a claude-code
```

将 `claude-code` 换成下表的 Agent 参数。只装到当前项目时把 `-g` 换成 `-p`。

## 主流 Coding Agent 目录与唤醒方式

常见 Agent 对应的 `--agent` 参数、默认目录与调用方式如下（完整支持列表见 [Vercel Skills CLI 支持列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)）：

| 工具 | `--agent` 参数 | 工程目录 | 全局目录（`-g`） | 会话中怎么叫它 |
|---|---|---|---|---|
| **Claude Code** | `claude-code` | `.claude/skills/` | `~/.claude/skills/` | `/harmonyos-development-skill` 或直接提问 ([文档](https://code.claude.com/docs/en/skills)) |
| **Codex** | `codex` | `.agents/skills/` | `~/.agents/skills/` | `$harmonyos-development-skill` 点名 ([文档](https://developers.openai.com/codex/skills)) |
| **Cursor** | `cursor` | `.agents/skills/` / `.cursor/skills/` | `~/.cursor/skills/` | `/harmonyos-development-skill` 或对话触发 ([文档](https://cursor.com/docs/skills)) |
| **OpenCode** | `opencode` | `.agents/skills/` / `.opencode/skills/` | `~/.config/opencode/skills/` | 在任务中指定技能名称 ([文档](https://opencode.ai/docs/skills/)) |
| **Antigravity** | `antigravity` | `.agents/skills/` | `~/.gemini/config/skills/` | 直接描述鸿蒙任务或点名该技能 |
| **Gemini CLI** | `gemini-cli` | `.agents/skills/` / `.gemini/skills/` | `~/.gemini/skills/` | 自动匹配，可用 `/skills list` 核对 ([文档](https://geminicli.com/docs/cli/skills/)) |
| **GitHub Copilot** | `github-copilot` | `.agents/skills/` / `.github/skills/` | `~/.copilot/skills/` | 对话提及；云端 Agent 需将项目目录入库 ([文档](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)) |
| **Windsurf / Cascade** | `windsurf` | `.windsurf/skills/` | `~/.codeium/windsurf/skills/` | 在 Cascade 对话中指定 `harmonyos-development-skill` |
| **Cline / Roo Code / Amp** | `cline` / `roo` / `amp` | `.cline/skills/` / `.roo/skills/` / `.agents/skills/` | `~/.cline/skills/` / `~/.roo/skills/` / `~/.config/agents/skills/` | 对话中指定技能（Amp 可用 `amp skills list`） |
| **Trae / CodeBuddy / Qoder / Kiro CLI** | `trae` / `codebuddy` / `qoder` / `kiro-cli` | 见[支持列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | 见[支持列表](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | 新会话中按技能名或鸿蒙关键词触发 |

> 多个客户端共用同一目录时，先在客户端确认实际加载路径，避免安装多个副本。

## 特定工具与图形化安装

[DevEco Code](#deveco-code) · [DeepSeek Harness](#deepseek-harness) · [Gemini CLI](#gemini-cli) · [腾讯 WorkBuddy](#腾讯-workbuddy)

### DevEco Code

先检查共享目录中的技能是否已加载。需要单独管理全局版本时，可克隆到 DevEco Code 的专用目录。

```bash
mkdir -p ~/.config/deveco/skills
git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git \
  ~/.config/deveco/skills/harmonyos-development-skill
```

仅在一个鸿蒙工程使用时，把 [ZIP](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/archive/refs/heads/main.zip) 解压到工程的 `.deveco/skills/harmonyos-development-skill/`，确认该目录直接包含 `SKILL.md`。安装或更新后重启 [DevEco Code](https://gitcode.com/openharmony-sig/deveco-code)。

### DeepSeek Harness

除了自动识别 `.agents/skills/` 与 `~/.agents/skills/`，也可克隆到 `$DSH_HOME/skills`（默认 `~/.dsh/skills/`）：

```bash
dsh_skill_root="${DSH_HOME:-$HOME/.dsh}/skills"
mkdir -p "$dsh_skill_root"
git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git \
  "$dsh_skill_root/harmonyos-development-skill"
```

### Gemini CLI

除了 `npx skills add ... -a gemini-cli`，也可使用原生命令安装并用 `/skills list` 或 `gemini skills list` 核对：

```bash
gemini skills install https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git
```

### 腾讯 WorkBuddy

下载[最新 ZIP](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/archive/refs/heads/main.zip) 并解压，在「技能 → 添加技能 → 上传技能」中选择直接包含 `SKILL.md` 的文件夹。导入后在「已安装」中核对 `harmonyos-development-skill`。[WorkBuddy 技能文档](https://intl.cloud.tencent.com/zh/document/product/1316/84503)


## 离线手动复制与跨规则接入

必须保证 `references/`、`scripts/` 与 `SKILL.md` 位于同一级目录。

<details>
<summary>展开查看：本地目录复制脚本（macOS / Linux / Windows PowerShell）与 Windows 长路径提醒</summary>

### macOS / Linux

先进入鸿蒙工程根目录，将 `SKILL_SRC` 改为本地技能包路径，将 `SKILLS_DIR` 改为目标工具目录（全局安装可设为 `"$HOME/.agents/skills"`）：

```bash
SKILL_SRC="/path/to/harmonyos-development-skill"
SKILLS_DIR=".agents/skills"
SKILL_DEST="$SKILLS_DIR/harmonyos-development-skill"

if [ ! -f "$SKILL_SRC/SKILL.md" ]; then
  printf '找不到技能入口：%s\n' "$SKILL_SRC" >&2
  false
elif [ -e "$SKILL_DEST" ] || [ -L "$SKILL_DEST" ]; then
  printf '目标已存在，请先确认如何处理旧版：%s\n' "$SKILL_DEST" >&2
  false
else
  mkdir -p "$SKILLS_DIR" && cp -R "$SKILL_SRC" "$SKILL_DEST" && test -f "$SKILL_DEST/SKILL.md"
fi
```

### Windows PowerShell

先进入鸿蒙工程根目录，修改 `$SkillSrc` 和 `$SkillsDir` 后运行（全局安装可改为 `Join-Path $HOME '.agents\skills'`）：

```powershell
$SkillSrc = 'C:\path\to\harmonyos-development-skill'
$SkillsDir = '.agents\skills'
$SkillDest = Join-Path $SkillsDir 'harmonyos-development-skill'

if (-not (Test-Path -LiteralPath (Join-Path $SkillSrc 'SKILL.md') -PathType Leaf)) {
    throw "找不到技能入口：$SkillSrc"
}
if (Test-Path -LiteralPath $SkillDest) {
    throw "目标已存在，请先确认如何处理旧版：$SkillDest"
}
New-Item -ItemType Directory -Path $SkillsDir -Force -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath $SkillSrc -Destination $SkillDest -Recurse -Force -ErrorAction Stop
Test-Path -LiteralPath (Join-Path $SkillDest 'SKILL.md') -PathType Leaf
```

> **Windows 长路径提醒**：完整文档库包含较深的子目录。若 Windows 报路径过长，请将技能包与鸿蒙工程放在较短的路径下，并确认系统和客户端已开启长路径支持（[Windows 路径长度说明](https://learn.microsoft.com/zh-cn/windows/win32/fileio/maximum-file-path-limitation)）。

</details>

<details>
<summary>展开查看：通过规则或上下文接入（Jules / Aider / Continue / 网页对话工具）</summary>

- **支持 `AGENTS.md` 的 Agent（如 Jules）**：将「处理鸿蒙任务前，按需读取 `<相对路径>/harmonyos-development-skill/SKILL.md`」追加到项目级 `AGENTS.md`，并确保运行环境可访问该路径（[Jules 文档](https://jules.google/docs/)）。
- **Aider**：从工程根目录运行 `aider --read /path/to/harmonyos-development-skill/SKILL.md`，按需再用 `--read` 挂载具体参考文档（[Aider 代码约定](https://aider.chat/docs/usage/conventions.html)）。
- **Continue**：先将技能放到 `.agents/skills/harmonyos-development-skill`，再在工程内创建 `.continue/rules/harmonyos.md`（[Continue Rules](https://docs.continue.dev/customize/deep-dives/rules)）：
  ```markdown
  ---
  name: HarmonyOS Development
  alwaysApply: true
  ---

  处理 HarmonyOS、ArkTS 或 ArkUI 任务时，读取项目内的
  `.agents/skills/harmonyos-development-skill/SKILL.md`，再按任务读取其中指向的参考资料。
  ```
- **网页版对话工具（ChatGPT、Gemini、DeepSeek、通义、Kimi 等）**：直接上传或粘贴 `SKILL.md` 与对应专题资料（如 [HarmonyOS 开发手册](../references/harmonyos-development-handbook/harmonyos-development/GUIDE.md)），并一并提供引用的参考文件。

</details>
