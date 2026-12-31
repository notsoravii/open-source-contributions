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
| **Pull Requests** | **2** (0 merged, 0 landed on `main`, 2 open, 0 closed unmerged) |
| **External Code Reviews** | **4** (`#206`, `#207`, `#208`, `#210`) |
| **Upstream Issues Filed** | **1** ([#212](https://github.com/nextjs/adapter-vercel/issues/212)) |
| **Tracked Audit Findings** | **23** ([#1–#23](https://github.com/notsoravii/open-source-contributions/issues)) |
| **Total Diff** | `+283 / -12` across 6 file changes |

---

## Pull Requests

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

## Code Reviews Submitted (4)

| Date | PR | Type | Summary |
| :---: | :--- | :---: | :--- |
| 2026-12-30 | [nextjs/adapter-vercel#210](https://github.com/nextjs/adapter-vercel/pull/210) | `COMMENT` | Flagged silent hung response if `render404` is undefined, loose `includes(modulePath)` check, and missing rethrow-path tests. |
| 2026-12-30 | [nextjs/adapter-vercel#208](https://github.com/nextjs/adapter-vercel/pull/208) | `COMMENT` | Caught `[[...slug]]` pre-extraction bug, `.segment.rsc` fallback regression, bucket precedence change, manual URL fast-path divergence, `~` encoding mismatch, and sync/async contract change. |
| 2026-12-30 | [nextjs/adapter-vercel#207](https://github.com/nextjs/adapter-vercel/pull/207) | `COMMENT` | Confirmed behavior equivalence; noted changeset/test overlap with `#208` and suggested asserting resolved entry in the new test. |
| 2026-12-30 | [nextjs/adapter-vercel#206](https://github.com/nextjs/adapter-vercel/pull/206) | `COMMENT` | Noted `findIndex(...) + 1` edge case, unused `500.html` write, and preview deploy verification note. |

---

## Tracked Audit Findings (23)

All 23 verified bugs from the 2026-12-30 audit of `nextjs/adapter-vercel` (deduplicated against open issues `#79`, `#133`, `#141`, `#150`, `#163`, `#209` and open PRs) are tracked as issues in this repository:

| Issue | Area | Title |
| :---: | :--- | :--- |
| [#1](https://github.com/notsoravii/open-source-contributions/issues/1) | `sourcemapped.ts` | `flattenSourceMap` drops all mappings (uses `new SourceMapGenerator` instead of `fromSourceMap`) |
| [#2](https://github.com/notsoravii/open-source-contributions/issues/2) | `sourcemapped.ts` | `removeInlinedSourceMap` deletes executable JS after block `sourceMappingURL` comments |
| [#3](https://github.com/notsoravii/open-source-contributions/issues/3) | `node-handler.ts` | `isAppDir` misclassifies Pages Router routes ending in `/page` or `/route` as App Router |
| [#4](https://github.com/notsoravii/open-source-contributions/issues/4) | `node-handler.ts` | chained `replaceAll` expands `$` replacement patterns in generated launcher JS |
| [#5](https://github.com/notsoravii/open-source-contributions/issues/5) | `node-handler.ts` | `fixMojibake` corrupts valid Unicode (`>0xFF`) and Latin-1 in `x-matched-path` |
| [#6](https://github.com/notsoravii/open-source-contributions/issues/6) | `edge-function-template.ts` | multiple `set-cookie` headers overwrite each other and malformed geo headers throw `URIError` |
| [#7](https://github.com/notsoravii/open-source-contributions/issues/7) | `get-edge-function-source.ts` | `getWasmImportStatements` interpolates unvalidated WASM key as JS identifier |
| [#8](https://github.com/notsoravii/open-source-contributions/issues/8) | `tracing.ts` | `preparedEntry()` allows Windows backslash path traversal out of `.vercel/otel/` |
| [#9](https://github.com/notsoravii/open-source-contributions/issues/9) | `outputs.ts` | `writeIfNotExists` lock fails to serialize 3+ callers and evicts active locks |
| [#10](https://github.com/notsoravii/open-source-contributions/issues/10) | `outputs.ts` | `handleStaticOutputs` writes `_next/static/not-found.txt` without creating parent dir |
| [#11](https://github.com/notsoravii/open-source-contributions/issues/11) | `outputs.ts` | `writeDeterministicRoutesManifest` mutates `require()`'s cached `routes-manifest.json` |
| [#12](https://github.com/notsoravii/open-source-contributions/issues/12) | `outputs.ts` | `usesSrcDirectory` ignores root `app/` and `pages/` when `src/` also exists |
| [#13](https://github.com/notsoravii/open-source-contributions/issues/13) | `go-outputs.ts` | non-atomic replacement deletes prior function before `fs.rename` succeeds |
| [#14](https://github.com/notsoravii/open-source-contributions/issues/14) | `go-outputs.ts` | identical-path collision exemption lets `proxy.go` overwrite `app/_middleware/route.go` |
| [#15](https://github.com/notsoravii/open-source-contributions/issues/15) | `routing.ts` | `modifyWithRewriteHeaders` mutates external `afterFiles` rewrites, drops `$`, and appends after `#hash` |
| [#16](https://github.com/notsoravii/open-source-contributions/issues/16) | `routing.ts` | `normalizeNextDataRoutes` leaves `/index(?:/)?` unanchored and `.json` unescaped |
| [#17](https://github.com/notsoravii/open-source-contributions/issues/17) | `routing.ts` | `denormalizeNextDataRoutes` rewrites `${basePath}/` to `${basePath}/_next/data/<id>/.json` |
| [#18](https://github.com/notsoravii/open-source-contributions/issues/18) | `index.ts` | redundant `staticFiles` loop breaks `/404`-over-`/_not-found` precedence and `.endsWith` false-matches nested routes |
| [#19](https://github.com/notsoravii/open-source-contributions/issues/19) | `index.ts` | pre-redirect `i18n` default-locale rewrites run even when `localeDetection` is false |
| [#20](https://github.com/notsoravii/open-source-contributions/issues/20) | `index.ts` | `i18n` `defaultLocale` miss-strip and locale redirects omit `basePath` (and `domain.locales` overwrites `defaultLocale`) |
| [#21](https://github.com/notsoravii/open-source-contributions/issues/21) | `index.ts` | root App Router RSC rewrite rule omits `$` end anchor (`^/?`) |
| [#22](https://github.com/notsoravii/open-source-contributions/issues/22) | `index.ts` | `x-matched-path` rule overwrites `/index/` with `/index` instead of `/` |
| [#23](https://github.com/notsoravii/open-source-contributions/issues/23) | `outputs.ts` | `fsSema.release()` outside `try/finally` can deadlock builds after 16 errors |

---
