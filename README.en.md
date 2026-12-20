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
  <a href="README.md">简体中文</a> · <strong>English</strong>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#update-the-skill"><strong>Update</strong></a> ·
  <a href="#verify-your-installation">Verify</a> ·
  <a href="#example-prompts">Examples</a> ·
  <a href="#command-line-tools">CLI tools</a>
</p>

Give your coding agent the SDK declarations and Huawei documentation it needs to write ArkTS and ArkUI, investigate compiler errors, and trace blank screens to the relevant files. A [single skill](SKILL.md) covers HarmonyOS NEXT apps and atomic services, with Immersive Light checks, DevEco workflows and 28 offline OpenHarmony documents in Chinese.

## Install

Use Node.js 22.20+ and Git. Pick one scope and select your client when prompted. For all your HarmonyOS projects, install globally.

```bash
npx skills add peryixing-lab/HarmonyOS-Development-Skill -g
```

For a single project, run this from the HarmonyOS project root.

```bash
npx skills add peryixing-lab/HarmonyOS-Development-Skill -p
```

Append `-a codex` or `-a claude-code` to select a specific client. See [DevEco Code](docs/installation.en.md#deveco-code), [WorkBuddy](docs/installation.en.md#tencent-workbuddy) or [other clients and manual installation](docs/installation.en.md).

## Update the skill

Use the method you originally installed with. Back up any edits to the installed files first. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) commands below target only `harmonyos-development-skill`. If you have both global and project copies, check which directory your agent loads.

**Global installation** (installed with `-g`)

```bash
npx skills update harmonyos-development-skill -g
```

**Project installation** (run from the directory containing `skills-lock.json`)

```bash
npx skills update harmonyos-development-skill -p
```

To check for available updates first, replace `update` with `check` in the corresponding command. If your team shares project skills via Git, commit the updated `skills-lock.json` along with any skill files already under version control.

| Other installation method | How to update |
| --- | --- |
| Git clone | Run `git status --short` inside the skill clone. With a clean working tree on `main` tracking `origin/main`, run `git pull --ff-only`. |
| ZIP or manual copy | Download the [latest ZIP](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/archive/refs/heads/main.zip). Move the old copy outside the skill search path, then place the full new folder in its original location. Keep `SKILL.md`, `references/` and `scripts/` together. |
| WorkBuddy or another GUI client | Reimport the full updated package in the original client and confirm that the new copy is active. |

Start a new session after updating. Restart DevEco Code if it still shows the old version. If the CLI cannot find the skill, check the installation scope and original installation method. To uninstall, run `npx skills remove harmonyos-development-skill` and append `-g` for a global copy.

## Verify your installation

Run `npx skills list -g` for a global install or `npx skills list` for a project install. Look for `harmonyos-development-skill`. You can also try this read-only prompt in a fresh session.

> Use harmonyos-development-skill. Show the path of the SKILL.md you loaded. Look up Navigation offline and return the topic ID and original source link. Leave my project unchanged.

Expect `Navigation` and an OpenHarmony source link. If the agent still uses the old version, check for `scripts/official-docs.mjs` in the active skill directory and look for a second copy in the project.

## Example prompts

| Task | Try asking |
| --- | --- |
| [Official documentation](references/official-docs/GUIDE.md) | Check Huawei's documentation for `uiMaterial`. Show the declaration in my SDK, the minimum version and the source link. |
| [ArkTS and ArkUI](references/arkts-arkui-coding/GUIDE.md) | Fix the first `arkts-no-any-unknown` error using the official rule. Preserve the existing state model and rebuild. |
| [Immersive Light](references/immersive-light-effect-development/GUIDE.md) | Run the 23 read-only checks on title bar materials, floating tabs and window restoration. Report risks by file and line. |
| [Atomic services](references/immersive-light-effect-development/references/atomic-service.md) | Keep the current navigation. Check long titles for overlap with the menu capsule and verify the 26.0.0 material and 26.0.1 sidebar requirements separately. |
| [Design to ArkUI](references/design-to-arkui/GUIDE.md) | Use the layout and interaction details from Figma, Pixso or MasterGo to implement a foldable layout and verify the build. |
| [DevEco builds](references/deveco-cli-workflows/GUIDE.md) | Find the first build failure, distinguish dependency, signing and code problems, and show how to verify the fix. |
| [App quality](references/app-quality-verification/GUIDE.md) | Check UX on the selected device and report reproducible steps with screenshots. |
| [Fault analysis](references/fault-log-analysis/GUIDE.md) | Analyze AppFreeze, CppCrash or JSCrash logs. For a blank screen with a live process, check route registration and the destination page first. |

## Command-line tools

Run these commands from the **skill package root**. See the [toolchain guide](references/toolchains.md) for build and device requirements.

### Search Huawei documentation

The [search script](scripts/official-docs.mjs) checks local SDK declarations and references, then sends public keywords to [Huawei's developer knowledge MCP](https://developer.huawei.com/consumer/cn/doc/start/hosknowledgemcp-0000002664603963/). No separate MCP installation is needed. Keep private code, credentials and full logs out of queries. Use `error -` to extract a diagnostic locally from standard input or `--offline` to disable online search.

```bash
node scripts/official-docs.mjs search uiMaterial "atomic service" --limit 3
node scripts/official-docs.mjs error arkts-no-any-unknown
node scripts/official-docs.mjs search Navigation --offline
```

Replace the document ID below with a result's `parent`. Omit `--find` to read the full document.

```bash
node scripts/official-docs.mjs read alliance/document/cn/harmonyos-references/arkts-apis-uimaterial --find isImmersiveMaterialSupported
```

### Search offline documents

```bash
node scripts/knowledge.mjs catalog
node scripts/knowledge.mjs search Navigation 路由
node scripts/knowledge.mjs read Navigation 1
```

### Audit Immersive Light

Replace the example path with your HarmonyOS project directory. Omit `--json` for Markdown. Check the bundle type and SDK before reviewing warnings against the [verification checklist](references/immersive-light-effect-development/references/quality-checklist.md).

```bash
python3 references/immersive-light-effect-development/scripts/audit_hds_effects.py "/path/to/harmonyos-project" --json
```

## Development and validation

Use Python 3.9+, Node.js 22.20+ and Bash to run the same offline checks as [GitHub Actions](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/actions/workflows/validate.yml). They cover script syntax, links, the offline index, simulated document searches, Immersive Light and fault analysis. No SDK or device is required.

```bash
python3 scripts/validate.py
```

[Skill entry](SKILL.md) · [Handbook](references/harmonyos-development-handbook/harmonyos-development/GUIDE.md) · [Topics and sources](references/sources.md) · [Commit history](https://github.com/peryixing-lab/HarmonyOS-Development-Skill/commits/main/)

## License and credits

Original content in this repository uses [MITNC-1.0](LICENSE). The handbook comes from [HarmonyOS AI Skill](https://github.com/DengShiyingA/harmonyos-ai-skill). The Immersive Light guide comes from [Immersive Light Effect Development Skill](https://github.com/peryixing-lab/Immersive-Light-Effect-Development-Skill). [OpenHarmony documentation](https://gitee.com/openharmony/docs) is by the OpenHarmony Project Contributors under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [knowledge index](references/openharmony-knowledge/index.json) for revisions and excerpt details. Each bundled topic retains its own license and attribution.

The license excludes Anthropic and the other parties defined in Section 2. Redistributors must retain the copyright and permission notices and Section 2.
