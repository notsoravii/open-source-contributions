# [garrytan/gstack](https://github.com/garrytan/gstack)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md)

> Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence, for Claude Code and other coding agents.

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 146,462 |
| **Forks** | 21,570 |
| **Primary Language** | TypeScript |
| **License** | MIT |
| **Pull Requests** | **3** (0 merged, 2 landed on `main`, 0 open, 1 closed unmerged) |
| **Total Diff** | `+109 / -15` across 15 file changes |

---

## Pull Requests

### [garrytan/gstack#5886](https://github.com/garrytan/gstack/pull/5886) — Warn when a declared test dependency can never select a test (#5377)

![Closed](https://img.shields.io/badge/Closed-6e7781?style=flat-square&logo=github) · **Enhancement** · **Pregate / CLI**

**Opened:** 2026-12-26 · **Closed:** 2026-12-26 · **Updated:** 2026-12-26

**Diff:** `+38 / -2` across **5** files · **Commits:** 1 · **Branch:** `fix/warn-dead-test-dependency` → `main`

**Summary:** Adds a warning in `gstack-pregate validate` when a declared `dependencies` entry references a target that can never select a test (e.g., an unrecognized `*.test.sh` file), while keeping policy validation passing and avoiding false positives for shared helpers imported by tests. Reuses the selection import graph lazily only when an entry looks suspicious.

**Testing / Verification:** Added test coverage in `test/pregate-selection.test.ts`, docs update in `docs/pregate.md`, and changelog fragment.

**Status & Maintainer Notes:** Self-closed shortly after opening. Maintainer bot `@capy-ai` later commented that the work was useful and confirmed the validation gap still existed on `main`.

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

**Status & Maintainer Notes:** Landed on `main` via [#5906](https://github.com/garrytan/gstack/pull/5906) with `@notsoravii` credited as co-author, verified against a real system proxy on both macOS and Windows.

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

**Status & Maintainer Notes:** Rebuilt and landed on `main` with credit in [#5983](https://github.com/garrytan/gstack/pull/5983) (commit [`8399c65`](https://github.com/garrytan/gstack/commit/8399c6519f47713465f3589ecdb317eb859188c1)). Closed by `@notsoravii` after landing.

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
