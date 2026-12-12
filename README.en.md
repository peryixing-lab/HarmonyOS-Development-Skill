<p align="center">
  <img src="./docs/banner.png" alt="HarmonyOS-Development-Skill" width="100%" />
</p>

<h1 align="center">HarmonyOS Development Skill</h1>

<p align="center">
  <strong>All-in-One HarmonyOS NEXT Full-Lifecycle Agent Skill · 28 Offline Docs · ArkTS Standards · Crash Triage</strong>
</p>

<p align="center">
  <a href="./README.md">简体中文</a> · <strong>English</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent%20Skill-npx%20skills%20add-7C3AED?style=flat-square" alt="Agent Skill" />
  <img src="https://img.shields.io/badge/HarmonyOS-NEXT%20API%2022--26-111111?style=flat-square" alt="HarmonyOS NEXT API 22-26" />
  <img src="https://img.shields.io/badge/Knowledge-28%20Offline%20Docs%20%C2%B7%20DFX-0EA5E9?style=flat-square" alt="28 Offline Docs and DFX" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="#installing-to-your-coding-agent"><strong>One-Line Install</strong></a> ·
  <a href="#what-this-skill-can-do">Core Capabilities</a> ·
  <a href="#verify-installation--try-these-prompts">Verify &amp; Prompts</a> ·
  <a href="#project-structure">Project Structure</a> ·
  <a href="#license--acknowledgments">License</a>
</p>

---

> Stop letting your Coding Agent cram TypeScript syntax into ArkTS — equip it with the full HarmonyOS NEXT handbook, 28 offline docs, DevEco workflows, and crash triage tools.

When building HarmonyOS NEXT apps, general-purpose AI coding assistants frequently fall into a few classic traps:

- Writing `any`, object literals as types, or dynamically extended properties into `.ets` files, lighting up DevEco builds with compiler errors;
- Mixing up legacy and modern APIs, reaching for the long-deprecated FA model or `@ohos.router`, or missing `@since`, `@syscap`, and permission declarations;
- Rebuilding design mockups "by eye" without extracting node evidence or handling multi-device breakpoints;
- Guessing blindly through trial and error whenever build errors, signing failures, or `AppFreeze` / `CppCrash` / `JSCrash` FaultLogs appear.

**`harmonyos-development-skill`** is a ready-to-use **full-lifecycle HarmonyOS NEXT development skill pack** ([Skill entry `SKILL.md`](SKILL.md)): it directs your Agent to look up official offline knowledge and rule cards before writing code, run builds and deployments through the DevEco CLI / Hvigor / HDC toolchain, and execute triage scripts directly when diagnosing on-device crashes.

---

## What This Skill Can Do

- **Offline API Lookup Without Guessing**: Bundles 28 curated excerpts and an index of OpenHarmony Chinese documentation, searchable locally via [`scripts/knowledge.mjs`](scripts/knowledge.mjs) for exact specs and `sourceUrl` entries covering Navigation, Window, Ability, state management, permissions, files, networking, logging, and more.
- **Enforce ArkTS / ArkUI Engineering Standards**: Loads API and rule cards on demand from the [Development Handbook](references/harmonyos-development-handbook/harmonyos-development/GUIDE.md) and [ArkTS/ArkUI Coding Guide](references/arkts-arkui-coding/GUIDE.md), strictly adhering to the Stage model, V1/V2 state management, and ArkTS static check rules.
- **Design-to-ArkUI Conversion**: Covers Pixso, Figma, and MasterGo workflows, handling source pre-checks, design evidence extraction, layout implementation, and build verification.
- **Build, Deployment & Automated Verification**: Chains `devecocli` (inspect, build, sign, deploy, screenshot, logs, hot reload) with `hvigorw` / `ohpm` / `hdc` fallbacks (see [Toolchains Guide](references/toolchains.md)), and supports AppAnalyzer health checks plus temporary DeepLink UI verification.
- **Crash Log Triage & Debugging**: Provides Python and Node.js parser scripts covering `AppFreeze`, `CppCrash`, and `JSCrash` FaultLog triage, as well as ArkTS runtime exceptions and HiLog evidence collection.

---

## Installing to Your Coding Agent

> Repository: `peryixing-lab/HarmonyOS-Development-Skill`
> Installed skill name: `harmonyos-development-skill`

### 1. Quick One-Line Install (Recommended, No Pre-Download Required)

As long as **Node.js 22.20+** is installed locally, a single `npx skills add` command automatically detects installed Coding Agents and completes setup (`references/` and `scripts/` are mounted alongside the skill):

```bash
# Global install (recommended: available across all HarmonyOS projects)
npx skills add peryixing-lab/HarmonyOS-Development-Skill -g

# Install into the current HarmonyOS project only (ideal for sharing via repo)
npx skills add peryixing-lab/HarmonyOS-Development-Skill
```

To try it without writing files to disk, or install silently for a specific tool:

```bash
# Generate skill context prompt without writing to disk
npx skills use peryixing-lab/HarmonyOS-Development-Skill@harmonyos-development-skill

# Non-interactive install to a specific Agent (e.g., Claude Code)
npx skills add peryixing-lab/HarmonyOS-Development-Skill -g -a claude-code -y
```

### 2. Major Coding Agent Directories & Invocation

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

> Tip: When multiple tools share `.agents/skills/` or `~/.agents/skills/`, you only need to install once. Installing globally with `-g` into `~/.agents/skills/` or `~/.claude/skills/` allows tools such as **DevEco Code** and **DeepSeek Harness** to scan and reuse it directly.

### 3. Tool-Specific & GUI Installation

[DevEco Code](#deveco-code) · [DeepSeek Harness](#deepseek-harness) · [Gemini CLI](#gemini-cli) · [Tencent WorkBuddy](#tencent-workbuddy)

#### DevEco Code

- **Method A (Zero Duplicate Config)**: If already installed via `npx skills add ... -g` into `~/.agents/skills/` or `~/.claude/skills/`, DevEco Code loads it automatically on startup.
- **Method B (Dedicated Global Directory)**: Clone directly into `~/.config/deveco/skills/` (note `~/.config/deveco/`, not `~/.deveco/`):
  ```bash
  mkdir -p ~/.config/deveco/skills
  git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git \
    ~/.config/deveco/skills/harmonyos-development-skill
  ```
- **Method C (Current HarmonyOS Project Only)**: Run from the project root to export into `.deveco/skills/harmonyos-development-skill/` (stripping `.git` to avoid nested-repo conflicts):
  ```bash
  skill_checkout="$(mktemp -d)"
  git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git "$skill_checkout"
  mkdir -p .deveco/skills
  git -C "$skill_checkout" archive --prefix=harmonyos-development-skill/ HEAD \
    | tar -x -C .deveco/skills
  rm -rf "$skill_checkout"
  ```

After installing or updating, **restart DevEco Code** and open a new session inside your HarmonyOS project ([DevEco Code Project Page](https://gitcode.com/openharmony-sig/deveco-code)).

#### DeepSeek Harness

In addition to auto-detecting `.agents/skills/` and `~/.agents/skills/`, you can clone into `$DSH_HOME/skills` (defaults to `~/.dsh/skills/`):

```bash
dsh_skill_root="${DSH_HOME:-$HOME/.dsh}/skills"
mkdir -p "$dsh_skill_root"
git clone --depth 1 https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git \
  "$dsh_skill_root/harmonyos-development-skill"
```

#### Gemini CLI

Besides `npx skills add ... -a gemini-cli`, you can install with the native command and verify with `/skills list` or `gemini skills list`:

```bash
gemini skills install https://github.com/peryixing-lab/HarmonyOS-Development-Skill.git
```

#### Tencent WorkBuddy

Ideal for direct upload and import in the desktop client ([WorkBuddy Skills Docs](https://intl.cloud.tencent.com/zh/document/product/1316/84503)):

1. Click **Code → Download ZIP** on the GitHub repo page (or package locally with the commands below):
   ```bash
   # Package from inside the Git repo (recommended; clean with no extra files)
   git archive --format=zip --output=../harmonyos-development-skill.zip HEAD

   # Or package from the parent directory (macOS / Linux)
   zip -qr harmonyos-development-skill.zip harmonyos-development-skill -x '*/.DS_Store' '*/.git*'
   ```
   ```powershell
   # Package from the parent directory in Windows PowerShell
   tar.exe -a -cf harmonyos-development-skill.zip harmonyos-development-skill
   ```
2. In WorkBuddy's left sidebar under **Skills → Add Skill → Upload Skill**, import the folder or ZIP file, then search for `harmonyos-development-skill` under **Installed**.

### 4. Offline Manual Copy & Rule-Based Integration

Ensure `references/`, `scripts/`, and `SKILL.md` stay in the same directory level.

<details>
<summary>Expand: Local directory copy scripts (macOS / Linux / Windows PowerShell) &amp; Windows long-path notice</summary>

#### macOS / Linux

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

#### Windows PowerShell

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
- **Web-based Chat Tools (ChatGPT, Gemini, DeepSeek, Qwen, Kimi, etc.)**: Upload or paste `SKILL.md` along with the relevant topic guide (such as [HarmonyOS Development Handbook](references/harmonyos-development-handbook/harmonyos-development/GUIDE.md)) and any referenced files.

</details>

### 5. Inspect, Update & Uninstall

```bash
# List installed skills (add -g for global)
npx skills list
npx skills list -g

# Check for remote updates / update / uninstall (add -g for global installs)
npx skills check
npx skills update harmonyos-development-skill
npx skills update -g
npx skills remove harmonyos-development-skill
npx skills remove -g harmonyos-development-skill
```

---

## Verify Installation & Try These Prompts

After opening a new session, verify the skill entry and relative paths with a read-only request first:

> Please use `harmonyos-development-skill`. First state which bundled documentation files you will consult, then explain how to verify compatible Navigation API versions in a HarmonyOS project. Do not modify any files yet.

For everyday development, you can prompt your Agent like this:

- **Write compliant ArkTS / check compatible versions**: `Use harmonyos-development-skill to review the current page's state management and ArkTS syntax, migrate Legacy router to Navigation, and check API compatibility under the target SDK.`
- **DevEco build & on-device verification**: `Following harmonyos-development-skill, use devecocli to check and build the current project, deploy it to the connected device, capture a home screen screenshot, and check the logs.`
- **Analyze a crash FaultLog**: `Use harmonyos-development-skill to triage this FaultLog: run the scripts first to pinpoint the root cause and exception stack frame, then propose a minimal fix.`

### Test Offline Doc Lookup Standalone

From the skill pack root directory, you can use Node.js directly to search the 28 bundled OpenHarmony documents:

```bash
node scripts/knowledge.mjs catalog
node scripts/knowledge.mjs search Navigation 路由  # searches Chinese keywords in bundled OpenHarmony docs
node scripts/knowledge.mjs read Navigation
node scripts/knowledge.mjs read Navigation 1
```

---

## Project Structure

```text
harmonyos-development-skill/
├── SKILL.md                           # Single Agent skill entry point
├── references/
│   ├── app-quality-verification/       # AppAnalyzer app quality verification
│   ├── arkts-arkui-coding/             # ArkTS and ArkUI coding standards
│   ├── arkts-crash-debugging/          # ArkTS runtime crash debugging
│   ├── deeplink-ui-verification/       # DeepLink UI verification
│   ├── design-to-arkui/               # Design-to-ArkUI workflows
│   ├── deveco-cli-workflows/          # DevEco CLI workflows
│   ├── fault-log-analysis/            # FaultLog triage and analysis
│   ├── harmonyos-development-handbook/ # HarmonyOS development handbook & samples
│   └── openharmony-knowledge/         # Offline docs, index, and provenance
└── scripts/knowledge.mjs             # Offline documentation search script
```

See [Sources & Directory](references/sources.md) for the full topic and source index.

---

## License & Acknowledgments

- Original root content and compiled distribution of this repository are licensed under the [MIT License](LICENSE).
- **HarmonyOS AI Skill** provides the HarmonyOS development handbook, examples, topic index, and distribution template. [Upstream Project](https://github.com/DengShiyingA/harmonyos-ai-skill) · [MIT License](references/harmonyos-development-handbook/LICENSE)
- **OpenHarmony Offline Knowledge** comes from the OpenHarmony Project Contributors under CC BY 4.0, with the knowledge index preserving original commits, per-article sources, and hashes. [OpenHarmony Docs Project](https://gitee.com/openharmony/docs) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Knowledge Index](references/openharmony-knowledge/index.json)

Licenses and attributions for other topics are stored in their respective directories; see [Sources & Directory](references/sources.md) for the complete list.
