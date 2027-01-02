# Detailed Open-Source Pull Request Log

[← Back to README](README.md) · [Mentions & Credits](MENTIONS.md) · [Machine-Readable Data](data/contributions.json)

Complete, detailed log of all **25 external public pull requests** authored by [@notsoravii](https://github.com/notsoravii) as of **2027-01-02**.

## Quick Index

- [Third-Party Upstream Pull Requests (20)](#third-party-upstream-pull-requests)
- [Organization Open-Source Releases — MemStack-AI (5)](#organization-open-source-releases--memstack-ai)
- [Own Public Fork Staging — notsoravii/freeCodeCamp (12)](#own-public-fork-staging--notsoraviifreecodecamp)

---

## Third-Party Upstream Pull Requests

> **20 PRs** across **8 repositories** (combined **1,094,693 stars**): **2 merged directly**, **6 landed on `main` with author/co-author credit**, **6 open**, **6 closed unmerged**.

### [garrytan/gstack#6053](https://github.com/garrytan/gstack/pull/6053) — Ask before docker compose down -v in /careful (#6052)

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Careful / Destructive-command guard**

**Opened:** 2027-01-02 · **Updated:** 2027-01-02

**Diff:** `+12 / -4` across **5** files · **Commits:** 1 · **Branch:** `fix/careful-compose-down-volumes` → `main`

**Linked Issue:** [#6052](https://github.com/garrytan/gstack/issues/6052) (/careful doesn't ask before `docker compose down -v`, which deletes the project's volumes)

**Summary:** Makes the `/careful` guard ask before `docker compose down -v` (also `--volumes`, `docker-compose` and `podman compose`), which deletes the project's named volumes, usually its local database. The guard already asked before `docker volume rm`. Plain `docker compose down` still runs without a question.

**Testing / Verification:** Added 7 rows to `test/careful-replay.test.ts`: the 4 that must ask fail on `main` and pass with the fix, and 3 controls stay allowed. Every CI check that ran passed (Linux, macOS, Windows). 13 existing guard tests fail locally on Windows 11, with or without the change.

**Status & Maintainer Notes:** Open with no conflicts. No maintainer review yet. gstack rebuilds accepted outside PRs itself and closes the original with credit.

<details>
<summary>Files changed (5)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `careful/bin/check-careful.sh` | `+2 / -2` |
| `ADDED` | `changelog.d/fix-careful-compose-down-volumes.md` | `+1 / -0` |
| `MODIFIED` | `lib/careful-prefilter.ts` | `+1 / -1` |
| `MODIFIED` | `test/careful-replay.test.ts` | `+7 / -0` |
| `MODIFIED` | `test/helpers/hook-fuzz.ts` | `+1 / -1` |

</details>

---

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

### [nextjs/adapter-vercel#213](https://github.com/nextjs/adapter-vercel/pull/213) — fix(routing): preserve anchor and skip external/unmatched afterFiles rewrites

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Routing / AfterFiles Rewrites**

**Opened:** 2026-12-31 · **Updated:** 2026-12-31

**Diff:** `+152 / -11` across **3** files · **Commits:** 1 · **Branch:** `fix/after-files-rewrite-rsc-suffix` → `main`

**Linked Issue:** [#212](https://github.com/nextjs/adapter-vercel/issues/212) (fix(routing): preserve anchor and skip external/unmatched rewrites in modifyWithRewriteHeaders)

**Summary:** Fixes four bugs in `modifyWithRewriteHeaders` when `isAfterFilesRewrite` is enabled: preserves the trailing `$` end anchor on `rewrite.src` (preventing `/about` from matching `/about/extra` and `/about-us`), skips external `http://` / `https://` rewrites, inserts `$rscsuff` before the earliest `?` or `#` delimiter, and only appends `$rscsuff` to `rewrite.dest` when `rewrite.src` actually gained the `(?<rscsuff>...)` capture group.

**Testing / Verification:** Added unit tests in `packages/adapter/src/routing.test.ts` (red baseline on `upstream/main`: 5 failed / 1 passed; after fix: 6/6 passed). `go-routing.test.ts` (3/3), `node-handler.test.ts` (18/18), `tracing.test.ts` (22/22), `tsc --noEmit`, `oxlint` (0 errors, 0 warnings in touched files), `oxfmt --check`, husky/lint-staged, and package build all passed.

**Status & Maintainer Notes:** Open and mergeable with 3/3 checks passing (`Socket Security: Project Report`, `Socket Security: Pull Request Alerts`, `Vercel Internal Security Review`).

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `ADDED` | `.changeset/fix-after-files-rewrite-rsc-suffix.md` | `+5 / -0` |
| `ADDED` | `packages/adapter/src/routing.test.ts` | `+124 / -0` |
| `MODIFIED` | `packages/adapter/src/routing.ts` | `+23 / -11` |

</details>

---

### [nextjs/adapter-vercel#211](https://github.com/nextjs/adapter-vercel/pull/211) — fix: omit images config when unoptimized or using a custom loader

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Images Config / Parity**

**Opened:** 2026-12-30 · **Updated:** 2026-12-30

**Diff:** `+131 / -1` across **3** files · **Commits:** 1 · **Branch:** `fix/images-config-unoptimized-loader` → `main`
  
**Linked Issue:** [#133](https://github.com/nextjs/adapter-vercel/issues/133) (getImagesConfig ignores images.unoptimized (and loader): Vercel Image Optimization stays enabled)

**Summary:** Fixes `getImagesConfig` ignoring `images.unoptimized: true` and non-default `images.loader` values, which caused `.vercel/output/config.json` to keep Vercel's managed `/_next/image` optimizer enabled even when explicitly disabled. Returns `undefined` when `(images.loader ?? 'default') !== 'default' || images.unoptimized === true`, matching `VercelConfig['images']` and legacy `@vercel/next` (`vercel/vercel@71cc4ca`).

**Testing / Verification:** Added 9 unit tests in `packages/adapter/src/utils.test.ts` (6 failed on `upstream/main`, 9 passed after fix). `tsc --noEmit`, `oxlint` (0 errors), `oxfmt --check` on touched files, husky pre-commit hook, and package build all passed.

**Status & Maintainer Notes:** Open and mergeable with 3/3 checks passing (`Socket Security: Project Report`, `Socket Security: Pull Request Alerts`, `Vercel Internal Security Review`).

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `ADDED` | `.changeset/fix-images-config-unoptimized-loader.md` | `+5 / -0` |
| `ADDED` | `packages/adapter/src/utils.test.ts` | `+117 / -0` |
| `MODIFIED` | `packages/adapter/src/utils.ts` | `+9 / -1` |

</details>

---

### [garrytan/gstack#5886](https://github.com/garrytan/gstack/pull/5886) — Warn when a declared test dependency can never select a test (#5377)

![Landed on main](https://img.shields.io/badge/Landed_on_main-2ea44f?style=flat-square&logo=git) · **Enhancement** · **Pregate / CLI**

**Opened:** 2026-12-26 · **Closed:** 2026-12-26 · **Updated:** 2026-12-26

**Diff:** `+38 / -2` across **5** files · **Commits:** 1 · **Branch:** `fix/warn-dead-test-dependency` → `main`

**Summary:** Adds a warning in `gstack-pregate validate` when a declared `dependencies` entry references a target that can never select a test (e.g., an unrecognized `*.test.sh` file), while keeping policy validation passing and avoiding false positives for shared helpers imported by tests. Reuses the selection import graph lazily only when an entry looks suspicious.

**Testing / Verification:** Added test coverage in `test/pregate-selection.test.ts`, docs update in `docs/pregate.md`, and changelog fragment.

**Status & Maintainer Notes:** Self-closed shortly after opening, then referenced in [#5904](https://github.com/garrytan/gstack/pull/5904) for handling imported helpers properly. Rebuilt and merged onto `main` by `@garrytan` in [#5965](https://github.com/garrytan/gstack/pull/5965) (commit [`217199ec`](https://github.com/garrytan/gstack/commit/217199ec0b7544a9524b9271c1b0d58a5421d6f9)) with `Co-authored-by: notsoravii`.

<details>
<summary>Files changed (5)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `bin/gstack-pregate` | `+4 / -1` |
| `ADDED` | `changelog.d/pregate-validate-dead-dependency.md` | `+1 / -0` |
| `MODIFIED` | `docs/pregate.md` | `+4 / -1` |
| `MODIFIED` | `lib/pregate/import-graph.ts` | `+11 / -0` |
| `MODIFIED` | `test/pregate-selection.test.ts` | `+18 / -0` |

</details>

---

### [garrytan/gstack#5885](https://github.com/garrytan/gstack/pull/5885) — Say where traffic goes when browse ignores an unusable proxy variable (#3454)

![Landed on main](https://img.shields.io/badge/Landed_on_main-2ea44f?style=flat-square&logo=git) · **Bug Fix** · **Browse / Proxy**

**Opened:** 2026-12-26 · **Closed:** 2026-12-26 · **Updated:** 2026-12-26

**Diff:** `+23 / -6` across **5** files · **Commits:** 1 · **Branch:** `fix/browse-unusable-proxy-warning` → `main`

**Summary:** Fixes the misleading proxy warning on macOS and Windows when an unusable proxy environment variable (such as `ftp://...`) is ignored. Previously it claimed "browse connects directly", even though Chromium only receives a direct-connection switch on Linux and still follows system proxy settings on macOS/Windows. Updated warning text, docs (`BROWSER.md`), and tests while preserving the direct wording in public-only mode.

**Testing / Verification:** Compiled `browse` and verified live against a daemon on Windows 11 with `HTTPS_PROXY=ftp://proxy.corp:21`; added `browse/test/proxy-env.test.ts` cases.

**Status & Maintainer Notes:** Rebuilt and merged onto `main` by `@garrytan` in [#5906](https://github.com/garrytan/gstack/pull/5906) (commit [`7625229f`](https://github.com/garrytan/gstack/commit/7625229f53fcb9145dbca51843e0d091391c6c25)) with `Co-authored-by: notsoravii` ("Found by @notsoravii in #5885 and reported in #3454"). Also credited on issue [#3454](https://github.com/garrytan/gstack/issues/3454#issuecomment-8095404321).

<details>
<summary>Files changed (5)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `BROWSER.md` | `+4 / -3` |
| `MODIFIED` | `browse/src/cli.ts` | `+1 / -1` |
| `MODIFIED` | `browse/src/proxy-config.ts` | `+4 / -2` |
| `MODIFIED` | `browse/test/proxy-env.test.ts` | `+13 / -0` |
| `ADDED` | `changelog.d/browse-unusable-proxy-warning.md` | `+1 / -0` |

</details>

---

### [garrytan/gstack#5884](https://github.com/garrytan/gstack/pull/5884) — Name every proxy variable to unset when browse refuses a running daemon (#3456)

![Landed on main](https://img.shields.io/badge/Landed_on_main-2ea44f?style=flat-square&logo=git) · **Bug Fix** · **Browse / Proxy**

**Opened:** 2026-12-26 · **Closed:** 2026-12-29 · **Updated:** 2026-12-29

**Diff:** `+48 / -7` across **5** files · **Commits:** 1 · **Branch:** `fix/browse-proxy-mismatch-remedy` → `main`

**Summary:** Fixes proxy-mismatch refusal advice on macOS and Windows to list every set proxy variable to unset instead of only the highest-precedence variable (which previously caused users to hit a second refusal after unsetting just one). Also ensures unsupported schemes written without slashes (e.g., `socks4:bob:pw@host:1080`) trigger the unsupported-scheme warning instead of being parsed as `http://`.

**Testing / Verification:** Compiled `browse` and verified live on Windows 11 against a running daemon. Independent contributor `@Barack-zero-to-one` confirmed all 6 proxy setups cleared cleanly (vs. 1/6 on `main`).

**Status & Maintainer Notes:** Rebuilt by `@garrytan` in [#5967](https://github.com/garrytan/gstack/pull/5967) and landed on `main` in [#5983](https://github.com/garrytan/gstack/pull/5983) (commit [`8399c651`](https://github.com/garrytan/gstack/commit/8399c6519f47713465f3589ecdb317eb859188c1)) with `Co-authored-by: notsoravii`. Also credited on issue [#3456](https://github.com/garrytan/gstack/issues/3456#issuecomment-8175153555).

<details>
<summary>Files changed (5)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `BROWSER.md` | `+1 / -1` |
| `MODIFIED` | `browse/src/cli.ts` | `+7 / -4` |
| `MODIFIED` | `browse/src/proxy-config.ts` | `+4 / -2` |
| `MODIFIED` | `browse/test/proxy-env.test.ts` | `+35 / -0` |
| `ADDED` | `changelog.d/browse-proxy-mismatch-remedy.md` | `+1 / -0` |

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

### [OpenHands/OpenHands#21058](https://github.com/OpenHands/OpenHands/pull/21058) — fix(chat): keep the agent and model picker on screen on a phone

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Chat UI / Mobile**

**Opened:** 2026-12-24 · **Updated:** 2026-12-29

**Diff:** `+127 / -12` across **3** files · **Commits:** 1 · **Branch:** `fix/home-picker-phone-viewport` → `main`
  
**Labels:** `type: fix`
  
**Linked Issue:** [#20652](https://github.com/OpenHands/OpenHands/issues/20652) ([Bug]: Home combined profile chooser extends past the phone viewport)

**Summary:** Keeps the New Chat agent and model picker inside the viewport on mobile screens (addressing #20652). When less than 240px of vertical room exists above the composer pill and more space is available below, flips the popover to open downward and caps its height to the available viewport space. Includes a responsive Playwright E2E spec checking bounding boxes at 320px and 390px viewports plus a before screenshot.

**Testing / Verification:** Added `tests/e2e/home-agent-model-picker-responsive.spec.ts` verifying real bounding boxes on 320px and 390px mobile viewports.

**Status & Maintainer Notes:** Awaiting maintainer review; no conflicts with `main` as of 2027-01-01. The "Validate PR description" check fails until a human-written testing note is added and a linked issue carries the `bug` label.

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `ADDED` | `.pr/picker-before.png` | `+0 / -0` |
| `MODIFIED` | `src/components/features/chat/components/chat-input-agent-model-picker.tsx` | `+19 / -12` |
| `ADDED` | `tests/e2e/home-agent-model-picker-responsive.spec.ts` | `+108 / -0` |

</details>

---

### [OpenHands/OpenHands#21056](https://github.com/OpenHands/OpenHands/pull/21056) — feat(factories): let a Table card's row count be set on the page

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Feature** · **Factories / Canvas UI**

**Opened:** 2026-12-24 · **Updated:** 2026-12-24

**Diff:** `+381 / -26` across **16** files · **Commits:** 2 · **Branch:** `feat/factory-table-card-rows` → `main`
  
**Labels:** `type: feat`
  
**Linked Issue:** [#20943](https://github.com/OpenHands/OpenHands/issues/20943) ([Feature]: Save factory card options, and let a Table card's row count be set on the page)

**Summary:** Adds a **Rows** selector (`3`, `5`, `10`, or the spec's declared count) to factory Table card options, persisted per placement as `max_rows` (addressing #20943). Sends `view: {"max_rows": n}` for both JSON and stream reads, clears the override when returning to the declared count (while still transmitting it if a saved override existed), and guards visibility behind `factoryPageCardOptions`. Includes unit/route/API tests, i18n strings, mock handlers, and review screenshots.

**Testing / Verification:** Updated/added tests in `automation-handlers.test.ts`, `factory-card-options.test.ts`, `table-metric-card.test.tsx`, `factories.test.tsx`, and `automation-service.api.test.ts`.

**Status & Maintainer Notes:** Awaiting maintainer review. As of 2027-01-01 the branch conflicts with `main` and needs a rebase. The "Validate PR description" check fails until a human-written testing note is added.

<details>
<summary>Files changed (16)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `ADDED` | `.pr/rows-editing.png` | `+0 / -0` |
| `ADDED` | `.pr/rows-saved.png` | `+0 / -0` |
| `MODIFIED` | `__tests__/api/automation-handlers.test.ts` | `+6 / -0` |
| `MODIFIED` | `__tests__/components/features/factories/factory-card-options.test.ts` | `+48 / -0` |
| `MODIFIED` | `__tests__/components/features/factories/table-metric-card.test.tsx` | `+1 / -1` |
| `MODIFIED` | `__tests__/routes/factories.test.tsx` | `+126 / -3` |
| `MODIFIED` | `src/api/automation-service/automation-service.api.test.ts` | `+44 / -0` |
| `MODIFIED` | `src/api/automation-service/automation-service.api.ts` | `+4 / -2` |
| `MODIFIED` | `src/components/features/factories/factory-card-options-popover.tsx` | `+40 / -3` |
| `MODIFIED` | `src/components/features/factories/factory-card-options.ts` | `+34 / -3` |
| `MODIFIED` | `src/components/features/factories/factory-cards.ts` | `+22 / -2` |
| `MODIFIED` | `src/components/features/factories/factory-run-overview.tsx` | `+8 / -2` |
| `MODIFIED` | `src/hooks/use-factory-layout.ts` | `+3 / -2` |
| `MODIFIED` | `src/i18n/translation.json` | `+18 / -0` |
| `MODIFIED` | `src/mocks/automation-handlers.ts` | `+18 / -7` |
| `MODIFIED` | `src/types/factory-cards.ts` | `+9 / -1` |

</details>

---

### [stanfordnlp/stanza#1751](https://github.com/stanfordnlp/stanza/pull/1751) — Fix 5 issues: FoundationCache pickling, SSL verify, CoreNLP annotator errors, CorefUD discontinuous mentions, and BERT max_length

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Bug Fix (Bundled)** · **Core / Models / Server**

**Opened:** 2026-11-28 · **Closed:** 2026-11-28 · **Updated:** 2026-11-28

**Diff:** `+493 / -76` across **12** files · **Commits:** 5 · **Branch:** `fix-5-issues` → `dev`

**Summary:** Attempted to resolve 5 Stanza issues in one PR against `dev`: (1) `FoundationCache` pickling (`__getstate__`/`__setstate__` omitting `threading.Lock`, #1242/#1007), (2) `ssl_verify` / `STANZA_SSL_VERIFY` support for downloads (#557), (3) `CoreNLPClient` prerequisite-annotator error hints (#105), (4) CorefUD `[part/total]` discontinuous span parsing (#1468), and (5) clamping transformer `model_max_length` to `max_position_embeddings` (#1294).

**Testing / Verification:** Ran mocked/offline unit tests across the 5 modified modules (network/model tests deselected).

**Status & Maintainer Notes:** Closed by maintainer (`AngledLuffa`), who criticized bundling unrelated fixes and specifically challenged the CorefUD discontinuous-mention conversion approach.

<details>
<summary>Files changed (12)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `stanza/models/common/bert_embedding.py` | `+31 / -6` |
| `MODIFIED` | `stanza/models/common/foundation_cache.py` | `+9 / -0` |
| `MODIFIED` | `stanza/pipeline/core.py` | `+5 / -2` |
| `MODIFIED` | `stanza/resources/common.py` | `+51 / -17` |
| `MODIFIED` | `stanza/resources/installation.py` | `+21 / -17` |
| `MODIFIED` | `stanza/server/client.py` | `+82 / -2` |
| `MODIFIED` | `stanza/tests/common/test_bert_embedding.py` | `+43 / -0` |
| `MODIFIED` | `stanza/tests/common/test_foundation_cache.py` | `+30 / -0` |
| `MODIFIED` | `stanza/tests/datasets/coref/test_convert_udcoref.py` | `+49 / -0` |
| `MODIFIED` | `stanza/tests/resources/test_common.py` | `+38 / -0` |
| `MODIFIED` | `stanza/tests/server/test_client_props.py` | `+49 / -1` |
| `MODIFIED` | `stanza/utils/datasets/coref/convert_udcoref.py` | `+85 / -31` |

</details>

---

### [freeCodeCamp/freeCodeCamp#71813](https://github.com/freeCodeCamp/freeCodeCamp/pull/71813) — fix(client): preserve state and alert on failed challenge submission

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Bug Fix** · **Learn Client / Redux**

**Opened:** 2026-11-27 · **Closed:** 2026-11-27 · **Updated:** 2026-11-27

**Diff:** `+312 / -31` across **4** files · **Commits:** 1 · **Branch:** `fix/challenge-submission-failures` → `main`
  
**Labels:** `platform: learn`, `deprioritized`

**Summary:** Preserves client state and alerts the user when a challenge submission fails, modifying `completion-epic.js` and `post-update.ts` with new Jest/unit tests (`completion-epic-failure.test.js` and `post-update.test.ts`).

**Testing / Verification:** Added 248 lines of unit test coverage across 2 new test files.

**Status & Maintainer Notes:** Closed after automated checklist validation flagged unchecked items and placeholder `Closes #XXXXX`; labeled `platform: learn` and `deprioritized`.

<details>
<summary>Files changed (4)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `ADDED` | `client/src/templates/Challenges/redux/completion-epic-failure.test.js` | `+212 / -0` |
| `MODIFIED` | `client/src/templates/Challenges/redux/completion-epic.js` | `+62 / -29` |
| `ADDED` | `client/src/templates/Challenges/utils/post-update.test.ts` | `+36 / -0` |
| `MODIFIED` | `client/src/templates/Challenges/utils/post-update.ts` | `+2 / -2` |

</details>

---

### [freeCodeCamp/freeCodeCamp#71812](https://github.com/freeCodeCamp/freeCodeCamp/pull/71812) — fix(a11y): announce quiz score after submission

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Accessibility** · **Learn Client / Quiz**

**Opened:** 2026-11-27 · **Closed:** 2026-11-27 · **Updated:** 2026-11-27

**Diff:** `+322 / -6` across **3** files · **Commits:** 1 · **Branch:** `fix/quiz-score-screen-reader-announcement` → `main`
  
**Labels:** `platform: learn`, `deprioritized`

**Summary:** Improves screen-reader accessibility by announcing quiz scores after submission. Updates `completion-modal.tsx` and `quiz/show.tsx`, and adds `quiz/show.test.tsx` (217 lines).

**Testing / Verification:** Added 217 lines of unit test coverage in `client/src/templates/Challenges/quiz/show.test.tsx`.

**Status & Maintainer Notes:** Closed after automated checklist validation flagged unchecked items and placeholder `Closes #XXXXX`; labeled `platform: learn` and `deprioritized`.

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `client/src/templates/Challenges/components/completion-modal.tsx` | `+3 / -0` |
| `ADDED` | `client/src/templates/Challenges/quiz/show.test.tsx` | `+217 / -0` |
| `MODIFIED` | `client/src/templates/Challenges/quiz/show.tsx` | `+102 / -6` |

</details>

---

### [google/zx#1508](https://github.com/google/zx/pull/1508) — fix: prevent shell options from environment variables

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Security Fix** · **Core / CLI Docs**

**Opened:** 2026-08-23 · **Closed:** 2026-08-28 · **Updated:** 2026-08-28

**Diff:** `+3 / -11` across **3** files · **Commits:** 1 · **Branch:** `fix-1435` → `main`
  
**Linked Issue:** [#1435](https://github.com/google/zx/issues/1435) ([Bug]: ZX_PREFIX / ZX_POSTFIX allow implicit global command injection via environment variables)

**Summary:** Addresses #1435 by removing `shell`, `prefix`, and `postfix` from `ENV_OPTS` in `src/core.ts` so `ZX_SHELL`, `ZX_PREFIX`, and `ZX_POSTFIX` environment variables cannot silently inject shell execution options, while preserving CLI and JS API configuration. Updated `docs/cli.md` and `docs/shell.md` accordingly.

**Testing / Verification:** Manually verified that `ZX_PREFIX`, `ZX_POSTFIX`, and `ZX_SHELL` are no longer loaded from the environment while other env vars keep working.

**Status & Maintainer Notes:** Approved by reviewer `@MuhammadNiazAli` (called straightforward and well-scoped), though closed unmerged; Google CLA check was pending/failed.

<details>
<summary>Files changed (3)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `docs/cli.md` | `+2 / -3` |
| `MODIFIED` | `docs/shell.md` | `+1 / -5` |
| `MODIFIED` | `src/core.ts` | `+0 / -3` |

</details>

---

### [stanfordnlp/stanza#1668](https://github.com/stanfordnlp/stanza/pull/1668) — Fix loading MIMIC no-CharLM lemma model

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Bug Fix** · **Lemma Trainer**

**Opened:** 2026-08-23 · **Merged:** 2026-08-23 · **Updated:** 2026-08-23

**Diff:** `+41 / -2` across **2** files · **Commits:** 1 · **Branch:** `fix-mimic-nocharlm-keyerror` → `main`

**Summary:** Fixes a `KeyError` when loading the English MIMIC no-CharLM lemma model (`mimic_nocharlm`). Treats `charlm_forward_file` and `charlm_backward_file` as optional checkpoint config keys using safe `.get()` lookups and adds a regression unit test covering checkpoints missing CharLM keys.

**Testing / Verification:** `python -m py_compile` and `git diff --check` passed; added `stanza/tests/lemma/test_lemma_trainer.py` (noted local Windows PyTorch DLL environment issue).

**Status & Maintainer Notes:** Merged the same day (2026-08-23) by `AngledLuffa`, who called it a helpful safety check even alongside model updates.

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `stanza/models/lemma/trainer.py` | `+2 / -2` |
| `MODIFIED` | `stanza/tests/lemma/test_lemma_trainer.py` | `+39 / -0` |

</details>

---

### [stanfordnlp/stanza#1667](https://github.com/stanfordnlp/stanza/pull/1667) — Fix loading MIMIC no-CharLM lemma model

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Bug Fix** · **Lemma Trainer**

**Opened:** 2026-08-23 · **Closed:** 2026-08-23 · **Updated:** 2026-08-23

**Diff:** `+41 / -2` across **2** files · **Commits:** 1 · **Branch:** `fix-mimic-nocharlm-keyerror` → `main`

**Summary:** Initial submission for the MIMIC no-CharLM lemma model `KeyError` fix (same 2-file patch and regression test as #1668) opened with the default PR template body before being replaced 5 minutes later by the completed PR #1668.

**Testing / Verification:** Same patch and test file as merged PR #1668.

**Status & Maintainer Notes:** Superseded by [#1668](https://github.com/stanfordnlp/stanza/pull/1668), which was merged on 2026-08-23.

<details>
<summary>Files changed (2)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `stanza/models/lemma/trainer.py` | `+2 / -2` |
| `MODIFIED` | `stanza/tests/lemma/test_lemma_trainer.py` | `+39 / -0` |

</details>

---

### [firstcontributions/first-contributions#123686](https://github.com/firstcontributions/first-contributions/pull/123686) — andrewcodess to Contributors list

![Merged](https://img.shields.io/badge/Merged-6f42c1?style=flat-square&logo=github) · **Documentation** · **Contributors List**

**Opened:** 2026-08-23 · **Merged:** 2026-08-23 · **Updated:** 2026-08-23

**Diff:** `+1 / -0` across **1** file · **Commits:** 1 · **Branch:** `andrewcodess` → `main`

**Summary:** First open-source workflow PR: added contributor handle `andrewcodess` to `Contributors.md`.

**Testing / Verification:** Single-line verified addition to `Contributors.md`.

**Status & Maintainer Notes:** Merged automatically via the `first-contributions` onboarding workflow.

<details>
<summary>Files changed (1)</summary>

| Status | File | Changes |
| :--- | :--- | :---: |
| `MODIFIED` | `Contributors.md` | `+1 / -0` |

</details>

---

## Organization Open-Source Releases — MemStack-AI

> **5 PRs** in [`MemStack-AI/Memstack-plugins`](https://github.com/MemStack-AI/Memstack-plugins) (all **5 merged**). Listed separately from third-party upstream contributions because `@notsoravii` is a member of the `MemStack-AI` organization.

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

## Own Public Fork Staging — `notsoravii/freeCodeCamp`

Separate from the upstream pull requests above, [`notsoravii/freeCodeCamp`](https://github.com/notsoravii/freeCodeCamp) contains **12 pull requests** (10 merged on fork, 2 open on fork) preparing curriculum, client, accessibility, and tooling fixes. These are **not** counted in the external open-source PR totals.

| PR | Title | State | Date | Diff |
| :--- | :--- | :---: | :---: | :---: |
| [#12](https://github.com/notsoravii/freeCodeCamp/pull/12) | fix(client): deduplicate identical challenge page titles | `MERGED` | 2026-11-27 | `+91 / -35` (13f) |
| [#11](https://github.com/notsoravii/freeCodeCamp/pull/11) | fix(client): invoke error action creators in settings sagas | `MERGED` | 2026-11-27 | `+182 / -33` (2f) |
| [#10](https://github.com/notsoravii/freeCodeCamp/pull/10) | fix(a11y): enable screen reader mode in interactive editor | `MERGED` | 2026-11-27 | `+212 / -45` (4f) |
| [#9](https://github.com/notsoravii/freeCodeCamp/pull/9) | fix(client): add copy-selection action in editor | `OPEN` | 2026-11-27 | `+231 / -18` (4f) |
| [#8](https://github.com/notsoravii/freeCodeCamp/pull/8) | fix(a11y): announce quiz score after submission | `MERGED` | 2026-11-27 | `+322 / -6` (3f) |
| [#7](https://github.com/notsoravii/freeCodeCamp/pull/7) | fix(client): preserve state on failed challenge submission | `MERGED` | 2026-11-27 | `+312 / -31` (4f) |
| [#6](https://github.com/notsoravii/freeCodeCamp/pull/6) | fix(tools): translate py, css, ts, and tsx comments | `MERGED` | 2026-11-27 | `+270 / -11` (4f) |
| [#5](https://github.com/notsoravii/freeCodeCamp/pull/5) | fix(curriculum): clarify Big O bounds in JS data structures | `MERGED` | 2026-11-27 | `+41 / -19` (1f) |
| [#4](https://github.com/notsoravii/freeCodeCamp/pull/4) | fix(curriculum): expand JS dynamic programming review | `MERGED` | 2026-11-27 | `+76 / -3` (1f) |
| [#3](https://github.com/notsoravii/freeCodeCamp/pull/3) | fix(curriculum): fix PetMood enum tests in Digital Pet Game | `MERGED` | 2026-11-27 | `+41 / -17` (1f) |
| [#2](https://github.com/notsoravii/freeCodeCamp/pull/2) | fix(curriculum): use loose null check in normalizer | `OPEN` | 2026-11-27 | `+9 / -9` (5f) |
| [#1](https://github.com/notsoravii/freeCodeCamp/pull/1) | fix(curriculum): allow type hints in Player Interface tests | `MERGED` | 2026-11-27 | `+32 / -4` (1f) |
