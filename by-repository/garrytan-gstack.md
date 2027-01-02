# [garrytan/gstack](https://github.com/garrytan/gstack)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents.

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 146,894 |
| **Forks** | 21,605 |
| **Primary Language** | TypeScript |
| **License** | MIT |
| **Pull Requests** | **4** (0 merged, 3 landed on `main`, 1 open, 0 closed unmerged) |
| **External Code Reviews** | **2** (`#6016`, `#6003`) |
| **Total Diff** | `+121 / -19` across 20 file changes |

---

## Maintainer Mentions & Upstream Credits — Garry Tan (CEO of YC)

| Date | By | Reference | Status | Quote / Note |
| :---: | :--- | :--- | :---: | :--- |
| 2026-12-26 | `@garrytan` | [browse says when the system's proxy can still apply (#5906)](https://github.com/garrytan/gstack/pull/5906) ([`7625229f`](https://github.com/garrytan/gstack/commit/7625229f53fcb9145dbca51843e0d091391c6c25)) | MERGED | Found by @notsoravii in #5885 and reported in #3454; `Co-authored-by: notsoravii <286130588+notsoravii@users.noreply.github.com>` |
| 2026-12-29 | `@garrytan` | [`gstack-pregate` runs `*.test.sh` suites and names dependency entries that select no test (#5965)](https://github.com/garrytan/gstack/pull/5965) ([`217199ec`](https://github.com/garrytan/gstack/commit/217199ec0b7544a9524b9271c1b0d58a5421d6f9)) | MERGED | Rebuilt from #5904 by @ferqis, with @notsoravii and @Barack-zero-to-one; reported in #5377 by @Markhenn and @st-h. Both new tests fail on the old code. (Co-authored-by: notsoravii) |
| 2026-12-29 | `@garrytan` | [The proxy advice from `browse` names every variable to unset (#5967)](https://github.com/garrytan/gstack/pull/5967) ([`cf3e59d5`](https://github.com/garrytan/gstack/commit/cf3e59d5d472bc731e80b38cf3704cf28fe1895a)) | CLOSED (landed via #5983) | Rebuilt from #5884 by @notsoravii, with @Barack-zero-to-one; reported in #3456. The two new tests fail on the old code. |
| 2026-12-29 | `@garrytan` | [Ten fixes from people outside the project, tested and landed together (#5983)](https://github.com/garrytan/gstack/pull/5983) ([`8399c651`](https://github.com/garrytan/gstack/commit/8399c6519f47713465f3589ecdb317eb859188c1)) | MERGED | \| The proxy advice from `browse` names every variable to unset \| #5967 \| @notsoravii, @Barack-zero-to-one (#5884, #3456) \| (Co-authored-by: notsoravii) |
| 2026-12-26 | `@capy-ai[bot]` | [Referenced on PR #5904 (Recognize shell test suites and warn about dead dependency mappings)](https://github.com/garrytan/gstack/pull/5904#issuecomment-8102213316) | OPEN | Cited `@notsoravii's #5886` in both the 2026-12-26 and 2026-12-27 review comments on `#5904` for correctly distinguishing shared helpers imported by tests. |
| 2026-12-26 | `@capy-ai[bot]` | [Credited on issue #3454 (browse macOS/Windows proxy warning)](https://github.com/garrytan/gstack/issues/3454#issuecomment-8095404321) | CLOSED | The second part is fixed on `main` (#5906, thanks to @notsoravii) and will be in the next release. |
| 2026-12-29 | `@capy-ai[bot]` | [Credited on issue #3456 (browse proxy mismatch remedy)](https://github.com/garrytan/gstack/issues/3456#issuecomment-8175153555) | OPEN | Two more leftovers from this one are fixed on `main` in #5983 (8399c65)... Thank you @notsoravii and @Barack-zero-to-one. |

---

## Pull Requests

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

## Code Reviews Submitted (2)

| Date | PR | Type | Summary |
| :---: | :--- | :---: | :--- |
| 2026-12-30 | [garrytan/gstack#6016](https://github.com/garrytan/gstack/pull/6016) | `COMMENT` | Flagged `scope.isConnected` form-field shadowing (vs prototype calls below it) and `ElementHandle` leaks on error paths in `clean-text.ts:552` and `server.ts:1144`. |
| 2026-12-30 | [garrytan/gstack#6003](https://github.com/garrytan/gstack/pull/6003) | `COMMENT` | Noted empty-string and trailing-slash edge cases in `isCoveredByExclusion` and minor `archivesHiddenNote` wording when matching `Xcode/Archives` directly. PR closed 2026-12-30; its change landed on `main` via [#6025](https://github.com/garrytan/gstack/pull/6025), credited to its author. |

---
