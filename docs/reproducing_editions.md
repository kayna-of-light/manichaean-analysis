# Reproducing the editions

The repo contains three generations of work on the Kephalaia. Only the first two are *editions*
(books); the third is the source reading that later editions should be built from.

| | What | Input | Where | Reproducible? |
|---|---|---|---|---|
| **v1.0** | *The Ancient Word*, first edition (139 pp.) | Gardner's English, layer-separated and restored | `output/pdfs/The_Ancient_Word_v1.0.pdf` | Yes, offline, from tracked data |
| **v1.1** | Revised edition (140 pp.) | Same data plus hard-coded corrections | `output/pdfs/The_Ancient_Word_v1.1.pdf` | Yes, offline, from tracked data |
| **v2** | Coptic-based edition (351 pp.) | A model transcription of the Coptic scans | `archive/kephalaia_v2/` | Rebuildable offline, **but not usable**: its Coptic is unreliable |
| **Reading** | Page-by-page reading of the printed Coptic edition as EpiDoc TEI | The scans in `data/kephalaia/scans/` | `data/kephalaia/epidoc/`, `docs/KEPHALAIA_READING_LEDGER.md` | Not an edition yet; see the ledger |

## Setup

```powershell
conda env create -f environment.yml
conda activate manichaean
```

The two v1 generators embed **Times New Roman** from `C:\Windows\Fonts\` and therefore only run on Windows
(or after changing `_FONT_DIR`). Coptic runs use `scripts/tools/fonts/NotoSansCoptic-Regular.ttf`.
The generators overwrite the tracked PDFs; copy them first if you want to compare.

## v1.0 and v1.1

Both are built from the same tracked files in `output/projects/kephalaia/`:

| File | Role |
|---|---|
| `book_structure.json` | Parts, sections and chapter order (stage 8) |
| `correspondence_lexicon.json` | The natural → spiritual lexicon (stage 7) |
| `core/chapters/ch_NNN.json` | The extracted teaching substrate (stage 4), 123 chapters |
| `restored/chapters/ch_NNN.json` | Restorations and spiritual readings (stage 5), 99 chapters |

```powershell
python scripts/tools/generate_book_pdf.py        # -> output/pdfs/The_Ancient_Word_v1.0.pdf
python scripts/tools/generate_book_v11_pdf.py    # -> output/pdfs/The_Ancient_Word_v1.1.pdf
python scripts/tools/compare_pdf_text.py OLD.pdf NEW.pdf
```

v1.1 contains its corrections (Manichaean-name substitutions, glossary term corrections) as tables inside
`generate_book_v11_pdf.py`; `scripts/glossary/coptic_glossary.yaml` is where the glossary decisions were first
recorded and is kept for that reason (it is also read by the archived v2 translation stages).

**Verified 2026-12-10, after the restructure:** both generators rebuild from the tracked data and the text of every
page equals the tracked PDF (v1.0: 139 pages, text digest `5b4b67adf2b5ef53`; v1.1: 140 pages, digest
`9fab34c5323258cc`). The files are not byte-identical (creation date, and for v1.0 an embedded font subset), so compare
text, not checksums.

### Rebuilding the data upstream of the generators

The numbered stages live in `scripts/projects/kephalaia/` (`config.yaml` holds the project settings) and can be run
from the repo root, for example `python scripts/projects/kephalaia/stage_3_score.py --project kephalaia`.
Their long-form description is in [`kephalaia_v1_pipeline.md`](kephalaia_v1_pipeline.md).

| Stage | Output | Reproducible? |
|---|---|---|
| 0 `stage_0_ingest.py` | `output/texts/*.md` from the OCR JSON in `data/` | Yes — verified: all 12 texts are byte-identical to the tracked files |
| 1 `stage_1_clean.py` | `cleaned/` | No (LLM); result is tracked |
| 2 `stage_2_discover.py` | `corpus_metadata.json` | No (LLM); result is tracked |
| 3 `stage_3_score.py` | `analysis/chapters/` (git-ignored) | Yes, deterministic, no LLM — verified identical across hash seeds |
| 4 `stage_4_extract.py` | `core/` | No (LLM); result is tracked |
| 5 `stage_5_restore.py` | `restored/` | No (LLM); result is tracked |
| 6 `stage_6_review.py` | `corpus_review.json` | No (LLM); result is tracked |
| 7 `stage_7_lexicon.py` | `correspondence_lexicon.json` | No (LLM); result is tracked |
| 8 `stage_8_compose.py` | `book_structure.json` | No (LLM); result is tracked |

The LLM stages need `secrets/azure_openai.env` (see the README). Because their output cannot be regenerated
identically, the tracked JSON files *are* the source of v1.0/v1.1; never delete them.

## v2 (archived)

```powershell
python archive/kephalaia_v2/scripts/generate_book_v2_pdf.py    # -> archive/kephalaia_v2/The_Ancient_Word_v2.pdf
```

Needs only `reportlab`. The rebuild is identical in text to a rebuild from before the restructure; it differs from the
tracked PDF on pages 31–38. The model-driven stages and the Coptic transcription are documented in
[`archive/kephalaia_v2/README.md`](../archive/kephalaia_v2/README.md). **Do not reuse anything derived from the v2
Coptic.**

## The reading

The reading project is described and governed by [`KEPHALAIA_READING_LEDGER.md`](KEPHALAIA_READING_LEDGER.md) and
the skill `.claude/skills/kephalaia-page-reading/SKILL.md`. Its tools are in `scripts/projects/kephalaia_reading/`; its
only input is the page scans in `data/kephalaia/scans/` (see [`data/kephalaia/README.md`](../data/kephalaia/README.md)).
