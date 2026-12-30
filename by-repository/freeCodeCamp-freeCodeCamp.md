# [freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free.

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 460,717 |
| **Forks** | 46,902 |
| **Primary Language** | TypeScript |
| **License** | BSD-3-Clause |
| **Pull Requests** | **2** (0 merged, 0 landed on `main`, 0 open, 2 closed unmerged) |
| **Total Diff** | `+634 / -37` across 7 file changes |

---

## Pull Requests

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
