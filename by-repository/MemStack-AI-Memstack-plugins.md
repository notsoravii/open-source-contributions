# [MemStack-AI/Memstack-plugins](https://github.com/MemStack-AI/Memstack-plugins)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> Open-source repository.

| Field | Value |
| :--- | :--- |
| **Category** | Organization Open-Source (`MemStack-AI`) |
| **Stars** | 1 |
| **Forks** | 0 |
| **Primary Language** | JavaScript |
| **License** | See repo |
| **Pull Requests** | **5** (5 merged, 0 landed on `main`, 0 open, 0 closed unmerged) |
| **Total Diff** | `+2,188 / -351` across 68 file changes |

---

## Pull Requests

### [MemStack-AI/Memstack-plugins#5](https://github.com/MemStack-AI/Memstack-plugins/pull/5) — MemStack plugins 0.1.6

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Release** · **Plugins (0.1.6)**

**Opened:** 2026-12-23 · **Merged:** 2026-12-23 · **Updated:** 2026-12-23

**Diff:** `+212 / -104` across **17** files · **Commits:** 1 · **Branch:** `release-0.1.6` → `main`

**Summary:** Releases MemStack plugins `0.1.6` (Claude Code, Cline, Antigravity, OpenCode) and Claude Desktop extension `0.1.1`. Adds `mem sources use <source>...` (saved in `.memstack.json`), skill guidance for reading npm/PyPI packages and public GitHub repos without indexing (e.g., `npm:zod@3.23.8`), multi-version repo handling, and updated README docs covering JetBrains Junie, Warp, Continue, LM Studio, and Roo Code.

**Testing / Verification:** `claude plugin validate` passed for marketplace and Claude Code plugin; plugin tests passing.

**Status & Maintainer Notes:** Organization release PR merged into `main`.

<details>
<summary>Files changed (17)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `README.md` | `+10 / -4` |
| `MODIFIED` | `plugins/README.md` | `+10 / -4` |
| `MODIFIED` | `plugins/amp/hook.mjs` | `+20 / -12` |
| `MODIFIED` | `plugins/amp/index.ts` | `+2 / -2` |
| `MODIFIED` | `plugins/antigravity/hook.mjs` | `+20 / -12` |
| `MODIFIED` | `plugins/antigravity/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/.claude-plugin/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/scripts/hook.mjs` | `+20 / -12` |
| `MODIFIED` | `plugins/claude-code/skills/memstack/SKILL.md` | `+61 / -13` |
| `MODIFIED` | `plugins/claude-desktop/manifest.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-desktop/server/hook.mjs` | `+20 / -12` |
| `MODIFIED` | `plugins/cline/hook.mjs` | `+20 / -12` |
| `MODIFIED` | `plugins/cline/index.js` | `+2 / -2` |
| `MODIFIED` | `plugins/cline/package.json` | `+1 / -1` |
| `MODIFIED` | `plugins/opencode/hook.mjs` | `+20 / -12` |
| `MODIFIED` | `plugins/opencode/index.js` | `+2 / -2` |
| `MODIFIED` | `plugins/opencode/package.json` | `+1 / -1` |

</details>

---

### [MemStack-AI/Memstack-plugins#4](https://github.com/MemStack-AI/Memstack-plugins/pull/4) — Agentic Search & Memory positioning, /mfeed

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Feature / Docs** · **Plugins / Positioning**

**Opened:** 2026-12-14 · **Merged:** 2026-12-14 · **Updated:** 2026-12-14

**Diff:** `+127 / -26` across **11** files · **Commits:** 1 · **Branch:** `positioning` → `main`

**Summary:** Updates all plugin manifests, marketplace metadata, and README intro with Agentic Search & Memory positioning. Adds the `/mfeed` command to Claude Code and updates `/mem:index`, `mem.mjs`, and `SKILL.md`.

**Testing / Verification:** Exported from `Recall-AI` `main` (`4c79105` / `#158`) with LF normalization.

**Status & Maintainer Notes:** Organization PR merged into `main`.

<details>
<summary>Files changed (11)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `.claude-plugin/marketplace.json` | `+2 / -2` |
| `MODIFIED` | `README.md` | `+2 / -0` |
| `MODIFIED` | `plugins/antigravity/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/.claude-plugin/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/commands/index.md` | `+2 / -2` |
| `ADDED` | `plugins/claude-code/commands/mfeed.md` | `+15 / -0` |
| `MODIFIED` | `plugins/claude-code/scripts/mem.mjs` | `+67 / -8` |
| `MODIFIED` | `plugins/claude-code/skills/memstack/SKILL.md` | `+33 / -8` |
| `MODIFIED` | `plugins/claude-desktop/manifest.json` | `+2 / -2` |
| `MODIFIED` | `plugins/cline/package.json` | `+1 / -1` |
| `MODIFIED` | `plugins/opencode/package.json` | `+1 / -1` |

</details>

---

### [MemStack-AI/Memstack-plugins#3](https://github.com/MemStack-AI/Memstack-plugins/pull/3) — MemStack plugins 0.1.5

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Release** · **Plugins (0.1.5)**

**Opened:** 2026-12-13 · **Merged:** 2026-12-13 · **Updated:** 2026-12-13

**Diff:** `+439 / -69` across **12** files · **Commits:** 1 · **Branch:** `release-0.1.5` → `main`

**Summary:** Releases MemStack plugins `0.1.5` across Claude Code, Antigravity, Cline, and OpenCode. Adds the `/mem:index` command (whole-PC dry-run indexing or single folder/file/URL/repo/HuggingFace/PDF indexing), expands the skill to cover Context, Atlas, and Documents, and updates the shared session hook for Context Sync.

**Testing / Verification:** `claude plugin validate` passed for marketplace and `plugins/claude-code`; LF check passed.

**Status & Maintainer Notes:** Organization release PR merged into `main`.

<details>
<summary>Files changed (12)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `plugins/amp/hook.mjs` | `+55 / -10` |
| `MODIFIED` | `plugins/antigravity/hook.mjs` | `+55 / -10` |
| `MODIFIED` | `plugins/antigravity/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/.claude-plugin/plugin.json` | `+1 / -1` |
| `ADDED` | `plugins/claude-code/commands/index.md` | `+18 / -0` |
| `MODIFIED` | `plugins/claude-code/scripts/hook.mjs` | `+55 / -10` |
| `MODIFIED` | `plugins/claude-code/skills/memstack/SKILL.md` | `+87 / -5` |
| `MODIFIED` | `plugins/claude-desktop/server/hook.mjs` | `+55 / -10` |
| `MODIFIED` | `plugins/cline/hook.mjs` | `+55 / -10` |
| `MODIFIED` | `plugins/cline/package.json` | `+1 / -1` |
| `MODIFIED` | `plugins/opencode/hook.mjs` | `+55 / -10` |
| `MODIFIED` | `plugins/opencode/package.json` | `+1 / -1` |

</details>

---

### [MemStack-AI/Memstack-plugins#2](https://github.com/MemStack-AI/Memstack-plugins/pull/2) — MemStack plugins 0.1.4

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Release** · **Plugins (0.1.4)**

**Opened:** 2026-12-12 · **Merged:** 2026-12-12 · **Updated:** 2026-12-12

**Diff:** `+1241 / -123` across **19** files · **Commits:** 1 · **Branch:** `release-0.1.4` → `main`

**Summary:** Releases MemStack plugins `0.1.4` and introduces the new Claude Desktop extension (`plugins/claude-desktop`). Adds `/mterra` (MemStack Terra research command), adds the initial `SKILL.md` (279 lines), removes deprecated Pages/standing-rules references from the shared session-start hook, and keeps hook cores byte-identical across plugins.

**Testing / Verification:** `claude plugin validate .` passed across marketplace and plugins.

**Status & Maintainer Notes:** Organization release PR merged into `main`.

<details>
<summary>Files changed (19)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `plugins/README.md` | `+1 / -1` |
| `MODIFIED` | `plugins/amp/hook.mjs` | `+50 / -22` |
| `MODIFIED` | `plugins/antigravity/hook.mjs` | `+50 / -22` |
| `MODIFIED` | `plugins/antigravity/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/browser/redact.js` | `+4 / -3` |
| `MODIFIED` | `plugins/claude-code/.claude-plugin/plugin.json` | `+1 / -1` |
| `ADDED` | `plugins/claude-code/commands/mterra.md` | `+15 / -0` |
| `MODIFIED` | `plugins/claude-code/scripts/hook.mjs` | `+50 / -22` |
| `MODIFIED` | `plugins/claude-code/scripts/mem.mjs` | `+48 / -3` |
| `ADDED` | `plugins/claude-code/skills/memstack/SKILL.md` | `+279 / -0` |
| `ADDED` | `plugins/claude-desktop/README.md` | `+10 / -0` |
| `ADDED` | `plugins/claude-desktop/manifest.json` | `+32 / -0` |
| `ADDED` | `plugins/claude-desktop/server/hook.mjs` | `+555 / -0` |
| `ADDED` | `plugins/claude-desktop/server/mcp.mjs` | `+41 / -0` |
| `MODIFIED` | `plugins/cline/hook.mjs` | `+50 / -22` |
| `MODIFIED` | `plugins/cline/package.json` | `+1 / -1` |
| `MODIFIED` | `plugins/opencode/hook.mjs` | `+50 / -22` |
| `MODIFIED` | `plugins/opencode/index.js` | `+2 / -2` |
| `MODIFIED` | `plugins/opencode/package.json` | `+1 / -1` |

</details>

---

### [MemStack-AI/Memstack-plugins#1](https://github.com/MemStack-AI/Memstack-plugins/pull/1) — MemStack plugins 0.1.3: recalled replies make no notes

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Release** · **Plugins (0.1.3)**

**Opened:** 2026-12-01 · **Merged:** 2026-12-01 · **Updated:** 2026-12-01

**Diff:** `+169 / -29` across **9** files · **Commits:** 1 · **Branch:** `release-0.1.3` → `main`

**Summary:** Releases MemStack plugins `0.1.3` across Claude Code, Antigravity, Cline, and OpenCode. Updates the shared hook core so replies informed by another realm's recalled notes are saved under `### Assistant (recalled)` without generating cross-realm notes.

**Testing / Verification:** Source repo suites passing at export time (CLI 48, plugins 18, web 438).

**Status & Maintainer Notes:** Organization release PR merged into `main`.

<details>
<summary>Files changed (9)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `plugins/amp/hook.mjs` | `+33 / -5` |
| `MODIFIED` | `plugins/antigravity/hook.mjs` | `+33 / -5` |
| `MODIFIED` | `plugins/antigravity/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/.claude-plugin/plugin.json` | `+1 / -1` |
| `MODIFIED` | `plugins/claude-code/scripts/hook.mjs` | `+33 / -5` |
| `MODIFIED` | `plugins/cline/hook.mjs` | `+33 / -5` |
| `MODIFIED` | `plugins/cline/package.json` | `+1 / -1` |
| `MODIFIED` | `plugins/opencode/hook.mjs` | `+33 / -5` |
| `MODIFIED` | `plugins/opencode/package.json` | `+1 / -1` |

</details>

---
