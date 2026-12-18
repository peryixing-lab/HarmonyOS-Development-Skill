# Installation by client

[Back to README](../README.en.md) · [Update an existing installation](../README.en.md#update-the-skill) · [简体中文](installation.md)

Select one installation method. Keep `SKILL.md`, `references/` and `scripts/` together. CLI examples use [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

```bash
npx skills add peryixing-lab/HarmonyOS-Development-Skill -g -a claude-code
```

Replace `claude-code` with the agent ID in the table. Use `-p` in place of `-g` to install in one project.

## Major Coding Agent Directories & Invocation

The `--agent` flags, default directories, and invocation methods for common Agents are listed below (see the [Vercel Skills CLI supported agents list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for the full list):

| Tool | `--agent` Flag | Project Directory | Global Directory (`-g`) | How to Invoke in Session |
|---|---|---|---|---|
| **Claude Code** | `claude-code` | `.claude/skills/` | `~/.claude/skills/` | `/harmonyos-development-skill` or ask directly ([Docs](https://code.claude.com/docs/en/skills)) |
| **Codex** | `codex` | `.agents/skills/` | `~/.agents/skills/` | Mention `$harmonyos-development-skill` ([Docs](https://developers.openai.com/codex/skills)) |
| **Cursor** | `cursor` | `.agents/skills/` / `.cursor/skills/` | `~/.cursor/skills/` | `/harmonyos-development-skill` or chat trigger ([Docs](https://cursor.com/docs/skills)) |
| **OpenCode** | `opencode` | `.agents/skills/` / `.opencode/skills/` | `~/.config/opencode/skills/` | Specify the skill name in your prompt ([Docs](https://opencode.ai/docs/skills/)) |
| **Antigravity** | `antigravity` | `.agents/skills/` | `~/.gemini/config/skills/` | Describe your HarmonyOS task or name the skill |
| **Gemini CLI** | `gemini-cli` | `.agents/skills/` / `.gemini/skills/` | `~/.gemini/skills/` | Auto-matched; check with `/skills list` ([Docs](https://geminicli.com/docs/cli/skills/)) |
| **GitHub Copilot** | `github-copilot` | `.agents/skills/` / `.github/skills/` | `~/.copilot/skills/` | Mention in chat; commit project folder for cloud Agent ([Docs](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)) |
| **Windsurf / Cascade** | `windsurf` | `.windsurf/skills/` | `~/.codeium/windsurf/skills/` | Specify `harmonyos-development-skill` in Cascade chat |
| **Cline / Roo Code / Amp** | `cline` / `roo` / `amp` | `.cline/skills/` / `.roo/skills/` / `.agents/skills/` | `~/.cline/skills/` / `~/.roo/skills/` / `~/.config/agents/skills/` | Specify skill in chat (`amp skills list` for Amp) |
| **Trae / CodeBuddy / Qoder / Kiro CLI** | `trae` / `codebuddy` / `qoder` / `kiro-cli` | See [supported list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | See [supported list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) | Trigger by skill name or HarmonyOS keywords in a new session |

> Check the active skill path in your client before installing a second copy.

## Tool-Specific & GUI Installation

[DevEco Code](#deveco-code) · [DeepSeek Harness](#deepseek-harness) · [Gemini CLI](#gemini-cli) · [Tencent WorkBuddy](#tencent-workbuddy)

### DevEco Code

Check whether DevEco Code already lists the skill from a shared directory. For a dedicated global clone, run the following commands.

```bash
mkdir -p ~/.config/deveco/skills
git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git \
  ~/.config/deveco/skills/harmonyos-development-skill
```

For a single project, extract the [ZIP](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/archive/refs/heads/main.zip) into `.deveco/skills/harmonyos-development-skill/`. Check that `SKILL.md` sits directly inside that folder. Restart [DevEco Code](https://gitcode.com/openharmony-sig/deveco-code) after installation or update.

### DeepSeek Harness

In addition to auto-detecting `.agents/skills/` and `~/.agents/skills/`, you can clone into `$DSH_HOME/skills` (defaults to `~/.dsh/skills/`):

```bash
dsh_skill_root="${DSH_HOME:-$HOME/.dsh}/skills"
mkdir -p "$dsh_skill_root"
git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git \
  "$dsh_skill_root/harmonyos-development-skill"
```

### Gemini CLI

Besides `npx skills add ... -a gemini-cli`, you can install with the native command and verify with `/skills list` or `gemini skills list`:

```bash
gemini skills install https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git
```

### Tencent WorkBuddy

Download the [latest ZIP](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/archive/refs/heads/main.zip). Extract it and choose the folder containing `SKILL.md` in **Skills → Add Skill → Upload Skill**. Verify `harmonyos-development-skill` under **Installed**. [WorkBuddy documentation](https://intl.cloud.tencent.com/zh/document/product/1316/84503)


## Offline Manual Copy & Rule-Based Integration

Ensure `references/`, `scripts/`, and `SKILL.md` stay in the same directory level.

<details>
<summary>Expand: Local directory copy scripts (macOS / Linux / Windows PowerShell) &amp; Windows long-path notice</summary>

### macOS / Linux

Navigate to your HarmonyOS project root, update `SKILL_SRC` to your local skill pack path, and set `SKILLS_DIR` to the target tool directory (for global install, set `"$HOME/.agents/skills"`):

```bash
SKILL_SRC="/path/to/harmonyos-development-skill"
SKILLS_DIR=".agents/skills"
SKILL_DEST="$SKILLS_DIR/harmonyos-development-skill"

if [ ! -f "$SKILL_SRC/SKILL.md" ]; then
  printf 'Skill entry not found: %s\n' "$SKILL_SRC" >&2
  false
elif [ -e "$SKILL_DEST" ] || [ -L "$SKILL_DEST" ]; then
  printf 'Destination already exists; decide how to handle the existing version first: %s\n' "$SKILL_DEST" >&2
  false
else
  mkdir -p "$SKILLS_DIR" && cp -R "$SKILL_SRC" "$SKILL_DEST" && test -f "$SKILL_DEST/SKILL.md"
fi
```

### Windows PowerShell

Navigate to your HarmonyOS project root, update `$SkillSrc` and `$SkillsDir`, and run (for global install, set `Join-Path $HOME '.agents\skills'`):

```powershell
$SkillSrc = 'C:\path\to\harmonyos-development-skill'
$SkillsDir = '.agents\skills'
$SkillDest = Join-Path $SkillsDir 'harmonyos-development-skill'

if (-not (Test-Path -LiteralPath (Join-Path $SkillSrc 'SKILL.md') -PathType Leaf)) {
    throw "Skill entry not found: $SkillSrc"
}
if (Test-Path -LiteralPath $SkillDest) {
    throw "Destination already exists; decide how to handle the existing version first: $SkillDest"
}
New-Item -ItemType Directory -Path $SkillsDir -Force -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath $SkillSrc -Destination $SkillDest -Recurse -Force -ErrorAction Stop
Test-Path -LiteralPath (Join-Path $SkillDest 'SKILL.md') -PathType Leaf
```

> **Windows Long-Path Notice**: The full documentation library contains deep subdirectories. If Windows reports paths that are too long, place the skill pack and HarmonyOS project under shorter directory paths and verify that long-path support is enabled in both Windows and your client ([Windows Maximum Path Length Limitation](https://learn.microsoft.com/zh-cn/windows/win32/fileio/maximum-file-path-limitation)).

</details>

<details>
<summary>Expand: Integration via rules or context (Jules / Aider / Continue / Web Chat Tools)</summary>

- **Agents supporting `AGENTS.md` (such as Jules)**: Append `"Before handling HarmonyOS tasks, read <relative-path>/harmonyos-development-skill/SKILL.md as needed"` to your project-level `AGENTS.md` and ensure the runtime environment can access that path ([Jules Docs](https://jules.google/docs/)).
- **Aider**: Run `aider --read /path/to/harmonyos-development-skill/SKILL.md` from the project root, and attach specific reference files via `--read` as needed ([Aider Conventions](https://aider.chat/docs/usage/conventions.html)).
- **Continue**: First place the skill at `.agents/skills/harmonyos-development-skill`, then create `.continue/rules/harmonyos.md` in your project ([Continue Rules](https://docs.continue.dev/customize/deep-dives/rules)):
  ```markdown
  ---
  name: HarmonyOS Development
  alwaysApply: true
  ---

  When working on HarmonyOS, ArkTS, or ArkUI tasks, read
  `.agents/skills/harmonyos-development-skill/SKILL.md` in the project, then read the referenced documentation it points to as needed.
  ```
- **Web-based Chat Tools (ChatGPT, Gemini, DeepSeek, Qwen, Kimi, etc.)**: Upload or paste `SKILL.md` along with the relevant topic guide (such as [HarmonyOS Development Handbook](../references/harmonyos-development-handbook/harmonyos-development/GUIDE.md)) and any referenced files.

</details>
