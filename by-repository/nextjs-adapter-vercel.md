# [nextjs/adapter-vercel](https://github.com/nextjs/adapter-vercel)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> The Next.js adapter for Vercel 

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 49 |
| **Forks** | 28 |
| **Primary Language** | TypeScript |
| **License** | See repo |
| **Pull Requests** | **1** (0 merged, 0 landed on `main`, 1 open, 0 closed unmerged) |
| **Total Diff** | `+131 / -1` across 3 file changes |

---

## Pull Requests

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
