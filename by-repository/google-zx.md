# [google/zx](https://github.com/google/zx)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> A tool for writing better scripts

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 45,893 |
| **Forks** | 1,342 |
| **Primary Language** | JavaScript |
| **License** | Apache-2.0 |
| **Pull Requests** | **1** (0 merged, 0 landed on `main`, 0 open, 1 closed unmerged) |
| **Total Diff** | `+3 / -11` across 3 file changes |

---

## Pull Requests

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
