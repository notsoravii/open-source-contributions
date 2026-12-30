# [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md)

> The agent that grows with you

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 277,763 |
| **Forks** | 63,869 |
| **Primary Language** | Python |
| **License** | See repo |
| **Pull Requests** | **4** (0 merged, 1 landed on `main`, 3 open, 0 closed unmerged) |
| **Total Diff** | `+204 / -5` across 9 file changes |

---

## Pull Requests

### [NousResearch/hermes-agent#176664](https://github.com/NousResearch/hermes-agent/pull/176664) — fix(desktop): show the "Waiting for network" notice instead of a slow model

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Desktop UI**

**Opened:** 2026-12-26 · **Updated:** 2026-12-26

**Diff:** `+12 / -1` across **2** files · **Commits:** 1 · **Branch:** `fix/desktop-network-wait-notice` → `main`
  
**Labels:** `type/bug`, `P2`
  
**Linked Issue:** [#175976](https://github.com/NousResearch/hermes-agent/issues/175976) ([Bug]: Desktop: "Waiting for network" is never shown, the chat says "taking longer than usual")

**Summary:** Fixes the Desktop app dropping the offline `"Waiting for network"` notice emitted as a `thinking.delta` event and instead displaying "taking longer than usual" as if the model were slow. Updates `providerWaitText` to accept the `🌐` marker and "waiting for network" phrasing, matching existing retry and auto-recovery handling.

**Testing / Verification:** Added unit tests matching `_announce_wait` byte-for-byte (with and without stop hint). Community verification (`whyyagswhy`) reported tests, lint, typecheck, and checks passing, with new cases failing on `main`.

**Status & Maintainer Notes:** Verified by reviewer `whyyagswhy` at head `accb2754`.

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `apps/desktop/src/store/provider-wait.test.ts` | `+11 / -0` |
| `MODIFIED` | `apps/desktop/src/store/provider-wait.ts` | `+1 / -1` |

</details>

---

### [NousResearch/hermes-agent#176663](https://github.com/NousResearch/hermes-agent/pull/176663) — fix(desktop): show the preview in windows narrower than 1024px

![Landed on main](https://img.shields.io/badge/Landed_on_main-2ea44f?style=flat-square&logo=git) · **Bug Fix** · **Desktop UI / CSS**

**Opened:** 2026-12-26 · **Closed:** 2026-12-28 · **Updated:** 2026-12-28

**Diff:** `+134 / -0` across **3** files · **Commits:** 2 · **Branch:** `fix/desktop-narrow-preview-blank` → `main`
  
**Labels:** `type/bug`, `P2`
  
**Linked Issue:** [#176456](https://github.com/NousResearch/hermes-agent/issues/176456) ([Bug]: Desktop preview is blank (0px high) in windows narrower than 1024px)

**Summary:** Fixes blank (0px-high) Desktop preview sheets in windows narrower than 1024px in the redesigned shell. Below the wide breakpoint the preview renders inside a `position: fixed` sheet while its live body used `position: absolute` with CSS `anchor()`, which cannot resolve an anchor inside a fixed ancestor. Gives `[data-pane-host][data-pane-overlay]` matching `position: fixed` and `z-index`, plus a unit test and a Playwright E2E spec (co-authored with `@Jtporter9`).

**Testing / Verification:** Unit test for matching `position`/`z-index` plus Playwright E2E spec (`narrow-preview-sheet.spec.ts`) tested on macOS by `@Jtporter9` at 961px viewport width.

**Status & Maintainer Notes:** Closed in favor of upstream merge [#178029](https://github.com/NousResearch/hermes-agent/pull/178029) (`6a52c0a7f4`): maintainer `@teknium1` confirmed the change landed on `main` with commits and authorship preserved.

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `ADDED` | `apps/desktop/e2e/core/narrow-preview-sheet.spec.ts` | `+104 / -0` |
| `ADDED` | `apps/desktop/src/app/redesign/narrow-overlay-host.test.ts` | `+23 / -0` |
| `MODIFIED` | `apps/desktop/src/app/redesign/portal-shell.css` | `+7 / -0` |

</details>

---

### [NousResearch/hermes-agent#176661](https://github.com/NousResearch/hermes-agent/pull/176661) — fix(desktop): give the past-chat search row its finished title and icon

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Desktop UI**

**Opened:** 2026-12-26 · **Updated:** 2026-12-29

**Diff:** `+32 / -3` across **2** files · **Commits:** 1 · **Branch:** `fix/desktop-session-search-title` → `main`
  
**Labels:** `type/bug`, `P3`, `sweeper:blast-contained`, `sweeper:area-desktop`, `sweeper:effort-small`, `sweeper:fix`, `sweeper:priority-3`, `sweeper:salvage-high`, `sweeper:bug`, `sweeper:code-confirmed`
  
**Linked Issue:** [#175985](https://github.com/NousResearch/hermes-agent/issues/175985) ([Bug]: Desktop: a finished search of past chats still reads "Searching past sessions" and has no icon)

**Summary:** Fixes past-chat search rows showing the wrong title and no icon ("Session Search" while running, and present-tense "Searching past sessions recall..." after completion). Adds a `session_search` -> `session_search_recall` alias in `TOOL_ALIASES` (avoiding locale-file churn) and a `titledTool()` helper so both direct and `tool_call`-bridged rows resolve the localized title, icon, and count noun.

**Testing / Verification:** Added tests for running and finished rows across both direct and bridged paths; verified against Node 24 and confirmed failing on original `main`.

**Status & Maintainer Notes:** Triaged by `@teknium1` (`hermes-sweeper` verdict: `keep_open`, `salvageability=high`) confirming the mismatch remains on `main` while noting the bridged unit test constructs the final `ToolPart` directly rather than going through `connector-tool.tsx`.

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model.test.ts` | `+17 / -0` |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model/index.ts` | `+15 / -3` |

</details>

---

### [NousResearch/hermes-agent#176660](https://github.com/NousResearch/hermes-agent/pull/176660) — fix(desktop): stop showing output size as a result count on code steps

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Desktop UI / Code Execution**

**Opened:** 2026-12-26 · **Updated:** 2026-12-26

**Diff:** `+26 / -1` across **2** files · **Commits:** 1 · **Branch:** `fix/desktop-execute-code-byte-count` → `main`
  
**Labels:** `type/bug`, `tool/code-exec`, `P3`
  
**Linked Issue:** [#175986](https://github.com/NousResearch/hermes-agent/issues/175986) ([Bug]: Desktop: a Python step shows the size of its output as "70 stdout_bytes" beside its title)

**Summary:** Stops `execute_code` tool steps from displaying output byte size (e.g., `70 stdout_bytes`) as a result count beside the step title. Updates the generic `countFromRecord` helper to skip `*byte(s)_count` and `*byte(s)_total` fields so byte sizes are never treated as item counts across any tool.

**Testing / Verification:** Added regression tests verifying no count label appears for `execute_code` results while legitimate `*_total` fields still display alongside byte fields. Verified by `whyyagswhy` at head `0b51aadf`.

**Status & Maintainer Notes:** Verified by reviewer `whyyagswhy` (`tests, lint, typecheck, checks and health pass, and both new tests fail on main`).

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model.test.ts` | `+24 / -0` |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model/index.ts` | `+2 / -1` |

</details>

---
