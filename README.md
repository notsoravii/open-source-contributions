# Open-Source Contributions — `@notsoravii`

A complete, verified record of every external public pull request authored by **armin** ([@notsoravii](https://github.com/notsoravii)).

![External PRs](https://img.shields.io/badge/External_PRs-21-0969da?style=flat-square&logo=github) ![Upstream Repos](https://img.shields.io/badge/Upstream_Repos-7-24292f?style=flat-square) ![Merged](https://img.shields.io/badge/Directly_Merged-7-6f42c1?style=flat-square) ![Landed on main](https://img.shields.io/badge/Landed_on_main-3-2ea44f?style=flat-square) ![Open](https://img.shields.io/badge/Open-5-bf8700?style=flat-square) ![Snapshot](https://img.shields.io/badge/Snapshot-2026--12--30-57606a?style=flat-square)

> **Transparency note:** Counts strictly separate **third-party upstream open-source PRs** (`16` PRs across `7` repos) from **organization open-source releases** (`5` PRs in `MemStack-AI/Memstack-plugins`) and **personal fork staging PRs** (`12` PRs in `notsoravii/freeCodeCamp`). Every closed PR includes its exact outcome from maintainer comments.

---

## Summary at a Glance

| Scope | Repositories | Total PRs | Directly Merged | Landed on `main`* | Open | Closed (Unmerged) | Lines (`+ / -`) | Files |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Third-Party Upstream** | 7 | **16** | 2 | 3 | 5 | 6 | `+2,034 / -186` | 70 |
| **Org Open-Source (`MemStack-AI`)** | 1 | **5** | 5 | 0 | 0 | 0 | `+2,188 / -351` | 68 |
| **All External Public PRs** | **8** | **21** | **7** | **3** | **5** | **6** | **`+4,222 / -537`** | **138** |

\* *"Landed on `main`" = closed pull requests whose fix was explicitly merged into upstream `main` via another maintainer PR with `@notsoravii` credited as author or co-author (`NousResearch/hermes-agent#176663` → `#178029`, `garrytan/gstack#5885` → `#5906`, `garrytan/gstack#5884` → `#5983`).*

- **Combined stars across 7 third-party upstream repositories:** **1,092,876**
- **Core focus areas:** AI agent desktop UX, mobile responsiveness, CLI/proxy diagnostics, NLP/ML library bug fixes, shell security, accessibility, and developer tooling plugins
- **Languages touched:** TypeScript, Python, JavaScript, CSS, Markdown
- **Active window:** `2026-08-23` → `2026-12-26` (snapshot refreshed `2026-12-30`)

---

## Repositories Contributed To

| Repository | Stars | Primary Lang | PRs | Breakdown | Detailed Page |
| :--- | :---: | :---: | :---: | :--- | :---: |
| [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) | 460,717 | TypeScript | **2** | 2 closed | [View](by-repository/freeCodeCamp-freeCodeCamp.md) |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 277,763 | Python | **4** | 1 landed, 3 open | [View](by-repository/NousResearch-hermes-agent.md) |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 146,462 | TypeScript | **3** | 2 landed, 1 closed | [View](by-repository/garrytan-gstack.md) |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96,696 | TypeScript | **2** | 2 open | [View](by-repository/OpenHands-OpenHands.md) |
| [firstcontributions/first-contributions](https://github.com/firstcontributions/first-contributions) | 57,381 | Documentation / Markdown | **1** | 1 merged | [View](by-repository/firstcontributions-first-contributions.md) |
| [google/zx](https://github.com/google/zx) | 45,897 | JavaScript | **1** | 1 closed | [View](by-repository/google-zx.md) |
| [stanfordnlp/stanza](https://github.com/stanfordnlp/stanza) | 7,960 | Python | **3** | 1 merged, 2 closed | [View](by-repository/stanfordnlp-stanza.md) |
| [MemStack-AI/Memstack-plugins](https://github.com/MemStack-AI/Memstack-plugins) *(org)* | 1 | JavaScript | **5** | 5 merged | [View](by-repository/MemStack-AI-Memstack-plugins.md) |

---

## Highlights (Merged & Landed Upstream)

| Repository & PR | Outcome | Impact |
| :--- | :---: | :--- |
| [NousResearch/hermes-agent#176663](https://github.com/NousResearch/hermes-agent/pull/176663) | 🟢 Landed on `main` | Fixed blank (0px-high) Desktop preview sheet below 1024px via matching `position: fixed` + `z-index`, with Playwright E2E spec. Merged into `main` in [#178029](https://github.com/NousResearch/hermes-agent/pull/178029) (`6a52c0a7f4`) with authorship kept. |
| [garrytan/gstack#5884](https://github.com/garrytan/gstack/pull/5884) | 🟢 Landed on `main` | Updated proxy-mismatch refusal advice to list every set proxy variable to unset and handled slashless unsupported schemes. Rebuilt & merged with credit in [#5983](https://github.com/garrytan/gstack/pull/5983) (`8399c65`). |
| [garrytan/gstack#5885](https://github.com/garrytan/gstack/pull/5885) | 🟢 Landed on `main` | Corrected misleading macOS/Windows proxy warning where Chromium still honors system proxy settings. Landed on `main` in [#5906](https://github.com/garrytan/gstack/pull/5906) as co-author. |
| [stanfordnlp/stanza#1668](https://github.com/stanfordnlp/stanza/pull/1668) | 🟣 Merged | Fixed `KeyError` when loading English MIMIC no-CharLM lemma checkpoints by using safe `.get()` lookups + regression test. Merged same day. |
| [firstcontributions/first-contributions#123686](https://github.com/firstcontributions/first-contributions/pull/123686) | 🟣 Merged | First open-source workflow PR adding contributor handle to `Contributors.md`. |

---

## All Third-Party Upstream Pull Requests (16)

Full per-PR write-ups (summary, testing notes, maintainer comments, and every modified file) are in [**CONTRIBUTIONS.md**](CONTRIBUTIONS.md).

| PR | Title | Type | Status | Date | Diff | Outcome Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| [garrytan/gstack#5886](https://github.com/garrytan/gstack/pull/5886) | Warn when a declared test dependency can never select a test (#5377) | Enhancement | ⚪ Closed | 2026-12-26 | `+38/-2` (5f) | Self-closed; maintainer confirmed gap valid |
| [garrytan/gstack#5885](https://github.com/garrytan/gstack/pull/5885) | Say where traffic goes when browse ignores an unusable proxy variable (#3454) | Bug Fix | 🟢 Landed on `main`* | 2026-12-26 | `+23/-6` (5f) | Landed on `main` via #5906 (co-author) |
| [garrytan/gstack#5884](https://github.com/garrytan/gstack/pull/5884) | Name every proxy variable to unset when browse refuses a running daemon (#3456) | Bug Fix | 🟢 Landed on `main`* | 2026-12-26 | `+48/-7` (5f) | Landed on `main` via #5983 (`8399c65`) |
| [NousResearch/hermes-agent#176664](https://github.com/NousResearch/hermes-agent/pull/176664) | fix(desktop): show the "Waiting for network" notice instead of a slow model | Bug Fix | 🟡 Open | 2026-12-26 | `+12/-1` (2f) | Verified by reviewer; awaiting merge |
| [NousResearch/hermes-agent#176663](https://github.com/NousResearch/hermes-agent/pull/176663) | fix(desktop): show the preview in windows narrower than 1024px | Bug Fix | 🟢 Landed on `main`* | 2026-12-26 | `+134/-0` (3f) | Landed on `main` via #178029 (`6a52c0a7f4`) |
| [NousResearch/hermes-agent#176661](https://github.com/NousResearch/hermes-agent/pull/176661) | fix(desktop): give the past-chat search row its finished title and icon | Bug Fix | 🟡 Open | 2026-12-26 | `+32/-3` (2f) | Triaged `keep_open` (`salvageability=high`) |
| [NousResearch/hermes-agent#176660](https://github.com/NousResearch/hermes-agent/pull/176660) | fix(desktop): stop showing output size as a result count on code steps | Bug Fix | 🟡 Open | 2026-12-26 | `+26/-1` (2f) | Verified by reviewer; awaiting merge |
| [OpenHands/OpenHands#21058](https://github.com/OpenHands/OpenHands/pull/21058) | fix(chat): keep the agent and model picker on screen on a phone | Bug Fix | 🟡 Open | 2026-12-24 | `+127/-12` (3f) | Open for review (Fixes #20652) |
| [OpenHands/OpenHands#21056](https://github.com/OpenHands/OpenHands/pull/21056) | feat(factories): let a Table card's row count be set on the page | Feature | 🟡 Open | 2026-12-24 | `+381/-26` (16f) | Open for review (Fixes #20943) |
| [stanfordnlp/stanza#1751](https://github.com/stanfordnlp/stanza/pull/1751) | Fix 5 issues: FoundationCache pickling, SSL verify, CoreNLP annotator errors, CorefUD discontinuous mentions, and BERT max_length | Bug Fix (Bundled) | ⚪ Closed | 2026-11-28 | `+493/-76` (12f) | Closed (5 issues bundled; see notes) |
| [freeCodeCamp/freeCodeCamp#71813](https://github.com/freeCodeCamp/freeCodeCamp/pull/71813) | fix(client): preserve state and alert on failed challenge submission | Bug Fix | ⚪ Closed | 2026-11-27 | `+312/-31` (4f) | Closed (`deprioritized`; checklist bot) |
| [freeCodeCamp/freeCodeCamp#71812](https://github.com/freeCodeCamp/freeCodeCamp/pull/71812) | fix(a11y): announce quiz score after submission | Accessibility | ⚪ Closed | 2026-11-27 | `+322/-6` (3f) | Closed (`deprioritized`; checklist bot) |
| [google/zx#1508](https://github.com/google/zx/pull/1508) | fix: prevent shell options from environment variables | Security Fix | ⚪ Closed | 2026-08-23 | `+3/-11` (3f) | Approved by reviewer; CLA check failed |
| [stanfordnlp/stanza#1668](https://github.com/stanfordnlp/stanza/pull/1668) | Fix loading MIMIC no-CharLM lemma model | Bug Fix | 🟣 Merged | 2026-08-23 | `+41/-2` (2f) | Merged into `main` same day |
| [stanfordnlp/stanza#1667](https://github.com/stanfordnlp/stanza/pull/1667) | Fix loading MIMIC no-CharLM lemma model | Bug Fix | ⚪ Closed | 2026-08-23 | `+41/-2` (2f) | Superseded by merged PR #1668 |
| [firstcontributions/first-contributions#123686](https://github.com/firstcontributions/first-contributions/pull/123686) | andrewcodess to Contributors list | Documentation | 🟣 Merged | 2026-08-23 | `+1/-0` (1f) | Merged via onboarding workflow |

---

## Organization Open-Source Releases — `MemStack-AI` (5)

Public plugin releases authored by `@notsoravii` in [`MemStack-AI/Memstack-plugins`](https://github.com/MemStack-AI/Memstack-plugins) (tracked separately from third-party upstream PRs).

| PR | Title | Status | Date | Diff | Summary |
| :--- | :--- | :---: | :---: | :---: | :--- |
| [Memstack-plugins#5](https://github.com/MemStack-AI/Memstack-plugins/pull/5) | MemStack plugins 0.1.6 | 🟣 Merged | 2026-12-23 | `+212/-104` (17f) | `0.1.6` plugins / `0.1.1` Desktop; `mem sources use`, npm/PyPI/GitHub unindexed reads |
| [Memstack-plugins#4](https://github.com/MemStack-AI/Memstack-plugins/pull/4) | Agentic Search & Memory positioning, /mfeed | 🟣 Merged | 2026-12-14 | `+127/-26` (11f) | Agentic Search & Memory positioning, `/mfeed` command, updated skill |
| [Memstack-plugins#3](https://github.com/MemStack-AI/Memstack-plugins/pull/3) | MemStack plugins 0.1.5 | 🟣 Merged | 2026-12-13 | `+439/-69` (12f) | `0.1.5` plugins; `/mem:index`, Context Sync hook, expanded skill docs |
| [Memstack-plugins#2](https://github.com/MemStack-AI/Memstack-plugins/pull/2) | MemStack plugins 0.1.4 | 🟣 Merged | 2026-12-12 | `+1241/-123` (19f) | `0.1.4` plugins; new Claude Desktop extension, `/mterra`, initial `SKILL.md` |
| [Memstack-plugins#1](https://github.com/MemStack-AI/Memstack-plugins/pull/1) | MemStack plugins 0.1.3: recalled replies make no notes | 🟣 Merged | 2026-12-01 | `+169/-29` (9f) | `0.1.3` plugins; cross-realm `### Assistant (recalled)` guard in hook core |

---

## Timeline

| Month | Upstream PRs | Org PRs | Key Activity |
| :--- | :---: | :---: | :--- |
| **Dec 2026** | 9 | 5 | Bug fixes & features in `NousResearch/hermes-agent` (4), `garrytan/gstack` (3), and `OpenHands/OpenHands` (2); `MemStack-AI/Memstack-plugins` releases `0.1.3`–`0.1.6` |
| **Nov 2026** | 3 | 0 | `stanfordnlp/stanza#1751` (bundled 5-issue attempt) and `freeCodeCamp/freeCodeCamp#71812`–`#71813` (a11y + client state fixes) |
| **Aug 2026** | 4 | 0 | First merged upstream bug fix (`stanfordnlp/stanza#1668`, superseding `#1667`), security fix (`google/zx#1508`), and `first-contributions#123686` |

---

## Forked Staging Work (Not Counted Above)

[`notsoravii/freeCodeCamp`](https://github.com/notsoravii/freeCodeCamp) holds **12 pull requests** (10 merged on the fork, 2 open on the fork) covering client, accessibility, curriculum, and tooling fixes. They are excluded from external contribution metrics and listed in [CONTRIBUTIONS.md](CONTRIBUTIONS.md#own-public-fork-staging--notsoraviifreecodecamp).

---

## Repository Structure

```text
open-source-contributions/
├── README.md                        # Overview, metrics, repo directory, and complete PR index
├── CONTRIBUTIONS.md                 # Full write-up of all 21 external PRs + changed file lists
├── by-repository/                   # Dedicated markdown page for each of the 8 repositories
├── data/contributions.json          # Structured JSON snapshot (all metadata & stats)
├── scripts/update_contributions.py  # Refresh script powered by GitHub CLI (`gh`)
└── LICENSE                          # MIT License
```

## Refreshing the Snapshot

With [GitHub CLI (`gh`)](https://cli.github.com/) authenticated:

```bash
python scripts/update_contributions.py
```

This writes a fresh raw pull request snapshot to `data/raw_prs_latest.json` so counts and statuses can be updated as open PRs merge.

## License

Documentation and scripts in this repository are released under the [MIT License](LICENSE). Individual pull requests remain subject to each upstream repository's own license.
