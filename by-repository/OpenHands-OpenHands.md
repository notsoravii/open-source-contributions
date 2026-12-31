# [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> 🙌 OpenHands: AI-Driven Development

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 96,743 |
| **Forks** | 13,044 |
| **Primary Language** | TypeScript |
| **License** | MIT |
| **Pull Requests** | **2** (0 merged, 0 landed on `main`, 2 open, 0 closed unmerged) |
| **Total Diff** | `+508 / -38` across 19 file changes |

---

## Pull Requests

### [OpenHands/OpenHands#21058](https://github.com/OpenHands/OpenHands/pull/21058) — fix(chat): keep the agent and model picker on screen on a phone

![Open](https://img.shields.io/badge/Open-1a7f37?style=flat-square&logo=github) · **Bug Fix** · **Chat UI / Mobile**

**Opened:** 2026-12-24 · **Updated:** 2026-12-29

**Diff:** `+127 / -12` across **3** files · **Commits:** 1 · **Branch:** `fix/home-picker-phone-viewport` → `main`
  
**Labels:** `type: fix`
  
**Linked Issue:** [#20652](https://github.com/OpenHands/OpenHands/issues/20652) ([Bug]: Home combined profile chooser extends past the phone viewport)

**Summary:** Keeps the New Chat agent and model picker inside the viewport on mobile screens (addressing #20652). When less than 240px of vertical room exists above the composer pill and more space is available below, flips the popover to open downward and caps its height to the available viewport space. Includes a responsive Playwright E2E spec checking bounding boxes at 320px and 390px viewports plus a before screenshot.

**Testing / Verification:** Added `tests/e2e/home-agent-model-picker-responsive.spec.ts` verifying real bounding boxes on 320px and 390px mobile viewports.

**Status & Maintainer Notes:** Awaiting maintainer review; no conflicts with `main` as of 2026-12-31. The "Validate PR description" check fails until a human-written testing note is added and a linked issue carries the `bug` label.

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

**Status & Maintainer Notes:** Awaiting maintainer review. As of 2026-12-31 the branch conflicts with `main` and needs a rebase. The "Validate PR description" check fails until a human-written testing note is added.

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
