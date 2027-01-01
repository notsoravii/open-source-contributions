# [stanfordnlp/stanza](https://github.com/stanfordnlp/stanza)

[← Back to README](../README.md) · [All PR Details](../CONTRIBUTIONS.md) · [Mentions & Credits](../MENTIONS.md)

> Stanford NLP Python library for tokenization, sentence segmentation, NER, and parsing of many human languages

| Field | Value |
| :--- | :--- |
| **Category** | Third-Party Upstream Open-Source |
| **Stars** | 7,961 |
| **Forks** | 969 |
| **Primary Language** | Python |
| **License** | See repo |
| **Pull Requests** | **3** (1 merged, 0 landed on `main`, 0 open, 2 closed unmerged) |
| **Total Diff** | `+575 / -80` across 16 file changes |

---

## Pull Requests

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
