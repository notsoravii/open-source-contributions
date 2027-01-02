# [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> The agent that grows with you

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 278,836 |
| **Forks** | 64,167 |
| **Primary Language** | Python |
| **License** | See repo |
| **Pull Requests** | **5** (0 merged, 3 landed on `main`, 1 open, 1 closed unmerged) |
| **Total Diff** | `+239 / -9` across 12 file changes |

---

## Maintainer Mentions & Upstream Credits

| Date | By | Reference | Status | Quote / Note |
| :---: | :--- | :--- | :---: | :--- |
| 2027-01-02 | `@teknium1` | [fix(context): @file: attaches shell scripts, LaTeX, PHP and CSV files as text (#181807)](https://github.com/NousResearch/hermes-agent/pull/181807) | OPEN | Based on #181520 by @notsoravii, with authorship kept. |
| 2027-01-02 | `@teknium1` | [Comment on PR #181520](https://github.com/NousResearch/hermes-agent/pull/181520#issuecomment-8296301630) | OPEN | Thanks @notsoravii! We opened #181807, which builds on this PR. It keeps your change as it is, with nothing added. Your commit keeps your authorship. |
| 2027-01-01 | `@teknium1` | [fix(desktop): small chat texts say what is so, and 40 more reviewed fixes (#180818)](https://github.com/NousResearch/hermes-agent/pull/180818) ([`342e4ffbc3`](https://github.com/NousResearch/hermes-agent/commit/342e4ffbc322b2baa943e70d103438f8b609b58a)) | MERGED | The search row builds on #176661 by @notsoravii (co-author). (Commit message: `Built on #176661`, `Co-authored-by: notsoravii`.) |
| 2026-12-31 | `@teknium1` | [fix(desktop): the chat says when it is waiting for the network, and a dismissed credits banner stays away (#180029)](https://github.com/NousResearch/hermes-agent/pull/180029) ([`2547c2d6b5`](https://github.com/NousResearch/hermes-agent/commit/2547c2d6b5d85fed81887733913ef3497a5e2c60)) | MERGED | **Credit** — Salvage of #176664 by @notsoravii. (Commit [`542c77e75e`](https://github.com/NousResearch/hermes-agent/commit/542c77e75eed6bd0d46430ab78bec61f98da91e9) authored by `notsoravii`.) |
| 2026-12-31 | `@teknium1` | [Closing thank-you on PR #176664](https://github.com/NousResearch/hermes-agent/pull/176664#issuecomment-8242908217) | CLOSED (landed via #180029) | Thank you @notsoravii. Your fix is on main with #180029 (2547c2d6b5), with your authorship kept and credit in the PR. We rebuilt it on current main and tested it with related reports. Closing this one, since the work has landed; if you still see the problem on current main, please say so here. |
| 2026-12-28 | `@teknium1` | [fix(desktop): HTML previews fill the panel in medium windows and on phones, and open from Overview in the Webapp (#178029)](https://github.com/NousResearch/hermes-agent/pull/178029) ([`6a52c0a7`](https://github.com/NousResearch/hermes-agent/commit/6a52c0a7f41994317f8b7bbbbe47b372b2dc30df)) | MERGED | **Credit** — Salvage of #176663 by @notsoravii |
| 2026-12-28 | `@teknium1` | [Closing thank-you on PR #176663](https://github.com/NousResearch/hermes-agent/pull/176663#issuecomment-8147819154) | CLOSED (landed via #178029) | Thank you @notsoravii. Your change is now on main as part of #178029 (merged as 6a52c0a7f4), with your commits and authorship kept: the HTML preview shows in windows and phones narrower than 1024px. |
| 2026-12-29 | `@teknium1` | [Maintainer review on PR #176661 (past-chat search row title & icon)](https://github.com/NousResearch/hermes-agent/pull/176661#pullrequestreview-6549283022) | CLOSED (landed via #180818) | Verdict: `keep_open`, `salvageability=high` — "Thanks for covering both the direct and bridged search rows. The mismatch remains on current main..." |
| 2026-12-26 | `@Jtporter9` | [Contributor thank-you & E2E collaboration on PR #176663](https://github.com/NousResearch/hermes-agent/pull/176663#issuecomment-8087595279) | CLOSED (landed via #178029) | Thank you, @notsoravii, I greatly appreciate it! Great work on this fix: it's a small, clean rule that solves the problem right where it happens. Thanks for adding the test so quickly, and for the co-author credit. |
| 2026-12-26 | `@whyyagswhy` | [Independent VERIFIED reviews on 4 PRs (#176660, #176661, #176663, #176664)](https://github.com/NousResearch/hermes-agent/pull/176660#issuecomment-8084682152) | VERIFIED (4/4) | `VERIFIED` on all four PRs (`#176660` at `0b51aadf`, `#176661` at `fb1c41ce`, `#176663` at `09e61d2a`, `#176664` at `accb2754`) — tests, lint, typecheck, checks, and health passing, with new cases failing on `main`. |

---

## Pull Requests

### [NousResearch/hermes-agent#181520](https://github.com/NousResearch/hermes-agent/pull/181520) — fix(context): attach shell scripts, LaTeX and CSV files as text

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Agent / Context References**

**Opened:** 2027-01-01 · **Updated:** 2027-01-02

**Diff:** `+35 / -4` across **3** files · **Commits:** 1 · **Branch:** `fix/context-ref-text-mime` → `main`

**Labels:** `type/bug`, `tool/file`, `P2`, `os/windows`

**Linked Issue:** [#181509](https://github.com/NousResearch/hermes-agent/issues/181509) ([Bug]: @file: treats shell scripts, LaTeX and PHP files (and CSV on Windows) as binary)

**Summary:** Fixes `@file:` telling the model that shell scripts, LaTeX, PHP and SVG files (and CSV on Windows with Office installed) are binary. A non-`text/` MIME type now makes a file binary only together with a known binary or document extension; otherwise the contents decide. Files that turn out not to be UTF-8 get the "available on disk" note instead of a bare codec error.

**Testing / Verification:** Added one parametrized test; the `.sh` and `.csv` cases fail on `main` and pass with the fix. Run on Windows 11 only; some context-reference tests that already fail on `main` there still fail (listed in the PR).

**Status & Maintainer Notes:** Open with no conflicts. On 2027-01-02 maintainer `@teknium1` opened [#181807](https://github.com/NousResearch/hermes-agent/pull/181807), which carries this commit forward unchanged with authorship kept and is not merged yet. No CI results on this PR.

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `agent/context_references.py` | `+11 / -2` |
| `MODIFIED` | `apps/docs/content/en/user-guide/features/context-references.md` | `+2 / -2` |
| `MODIFIED` | `tests/agent/test_context_references.py` | `+22 / -0` |

</details>

---

### [NousResearch/hermes-agent#176664](https://github.com/NousResearch/hermes-agent/pull/176664) — fix(desktop): show the "Waiting for network" notice instead of a slow model

![Landed on main](https://img.shields.io/badge/Landed_on_main-2ea44f?style=flat-square&logo=git) · **Bug Fix** · **Desktop UI**

**Opened:** 2026-12-26 · **Closed:** 2026-12-31 · **Updated:** 2026-12-31

**Diff:** `+12 / -1` across **2** files · **Commits:** 1 · **Branch:** `fix/desktop-network-wait-notice` → `main`
  
**Labels:** `type/bug`, `P2`
  
**Linked Issue:** [#175976](https://github.com/NousResearch/hermes-agent/issues/175976) ([Bug]: Desktop: "Waiting for network" is never shown, the chat says "taking longer than usual")

**Summary:** Fixes the Desktop app dropping the offline `"Waiting for network"` notice emitted as a `thinking.delta` event and instead displaying "taking longer than usual" as if the model were slow. Updates `providerWaitText` to accept the `🌐` marker and "waiting for network" phrasing, matching existing retry and auto-recovery handling.

**Testing / Verification:** Added unit tests matching `_announce_wait` byte-for-byte (with and without stop hint). Community verification (`whyyagswhy`) reported tests, lint, typecheck, and checks passing, with new cases failing on `main`.

**Status & Maintainer Notes:** Closed in favor of upstream merge [#180029](https://github.com/NousResearch/hermes-agent/pull/180029) (`2547c2d6b5`): maintainer `@teknium1` confirmed the fix landed on `main` with authorship preserved (commit [`542c77e75e`](https://github.com/NousResearch/hermes-agent/commit/542c77e75eed6bd0d46430ab78bec61f98da91e9)) and credit in the PR body (`Salvage of #176664 by @notsoravii.`). Previously verified by reviewer `whyyagswhy` at head `accb2754`.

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

![Landed on main](https://img.shields.io/badge/Landed_on_main-2ea44f?style=flat-square&logo=git) · **Bug Fix** · **Desktop UI**

**Opened:** 2026-12-26 · **Closed:** 2027-01-01 · **Updated:** 2027-01-01

**Diff:** `+32 / -3` across **2** files · **Commits:** 1 · **Branch:** `fix/desktop-session-search-title` → `main`
  
**Labels:** `type/bug`, `P3`, `sweeper:blast-contained`, `sweeper:area-desktop`, `sweeper:effort-small`, `sweeper:fix`, `sweeper:priority-3`, `sweeper:salvage-high`, `sweeper:bug`, `sweeper:code-confirmed`
  
**Linked Issue:** [#175985](https://github.com/NousResearch/hermes-agent/issues/175985) ([Bug]: Desktop: a finished search of past chats still reads "Searching past sessions" and has no icon)

**Summary:** Fixes past-chat search rows showing the wrong title and no icon ("Session Search" while running, and present-tense "Searching past sessions recall..." after completion). Adds a `session_search` -> `session_search_recall` alias in `TOOL_ALIASES` (avoiding locale-file churn) and a `titledTool()` helper so both direct and `tool_call`-bridged rows resolve the localized title, icon, and count noun.

**Testing / Verification:** Added tests for running and finished rows across both direct and bridged paths; verified against Node 24 and confirmed failing on original `main`.

**Status & Maintainer Notes:** Landed on `main` through [#180818](https://github.com/NousResearch/hermes-agent/pull/180818), merged by `@teknium1` on 2027-01-01. Commit [`342e4ffbc3`](https://github.com/NousResearch/hermes-agent/commit/342e4ffbc322b2baa943e70d103438f8b609b58a) says `Built on #176661` and carries `Co-authored-by: notsoravii`; the PR body credits *"The search row builds on #176661 by @notsoravii (co-author)."* The original PR was closed on 2027-01-01, pointing to `#180818`. Earlier triage: `keep_open`, `salvageability=high`.

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model.test.ts` | `+17 / -0` |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model/index.ts` | `+15 / -3` |

</details>

---

### [NousResearch/hermes-agent#176660](https://github.com/NousResearch/hermes-agent/pull/176660) — fix(desktop): stop showing output size as a result count on code steps

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Bug Fix** · **Desktop UI / Code Execution**

**Opened:** 2026-12-26 · **Closed:** 2027-01-01 · **Updated:** 2027-01-01

**Diff:** `+26 / -1` across **2** files · **Commits:** 1 · **Branch:** `fix/desktop-execute-code-byte-count` → `main`
  
**Labels:** `type/bug`, `tool/code-exec`, `P3`
  
**Linked Issue:** [#175986](https://github.com/NousResearch/hermes-agent/issues/175986) ([Bug]: Desktop: a Python step shows the size of its output as "70 stdout_bytes" beside its title)

**Summary:** Stops `execute_code` tool steps from displaying output byte size (e.g., `70 stdout_bytes`) as a result count beside the step title. Updates the generic `countFromRecord` helper to skip `*byte(s)_count` and `*byte(s)_total` fields so byte sizes are never treated as item counts across any tool.

**Testing / Verification:** Added regression tests verifying no count label appears for `execute_code` results while legitimate `*_total` fields still display alongside byte fields. Verified by `whyyagswhy` at head `0b51aadf`.

**Status & Maintainer Notes:** Verified by reviewer `whyyagswhy` (`tests, lint, typecheck, checks and health pass, and both new tests fail on main`). Overtaken on 2026-12-30: [#180078](https://github.com/NousResearch/hermes-agent/pull/180078) by `@ghgoodreau` fixed the same issue on `main` and does not mention this PR. Closed by `@notsoravii` on 2027-01-01 as no longer needed.

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model.test.ts` | `+24 / -0` |
| `MODIFIED` | `apps/desktop/src/components/assistant-ui/tool/fallback-model/index.ts` | `+2 / -1` |

</details>

---
