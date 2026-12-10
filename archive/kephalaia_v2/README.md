# Kephalaia v2 — archived

> **Do not use this folder as a source for the Coptic text or anything derived from it.**
> The Coptic input of v2 was produced by a two-pass model transcription of the page scans
> and contains errors that no later stage can detect. The translation, chapters, scores,
> teachings, readings, restorations, lexicon and the PDF inherit them. It is kept only so the
> work stays reproducible and its history stays readable.
>
> The reliable Coptic is the page-by-page reading in
> [`data/kephalaia/epidoc/`](../../data/kephalaia/epidoc/) (see
> [`docs/KEPHALAIA_READING_LEDGER.md`](../../docs/KEPHALAIA_READING_LEDGER.md)).

## What v2 was

An attempt to build the *Ancient Word* edition from the Coptic instead of from Gardner's English:
extract page scans → transcribe (two passes) → translate line by line → assemble chapters →
score → extract teachings → read correspondentially → restore → compose a book.
Editions v1.0 and v1.1 do **not** depend on anything here (they are English-based; see
[`docs/reproducing_editions.md`](../../docs/reproducing_editions.md)).

## Layout

| Path | Content |
|---|---|
| `The_Ancient_Word_v2.pdf` | The v2 book (351 pages) |
| `scripts/` | The pipeline stages (`stage_*`, `pipeline_base.py`, `build_chapter_index.py`), the PDF generator `generate_book_v2_pdf.py`, the transcription and translation drivers and the page extractors |
| `scripts/superseded/` | Earlier single-pass versions of the transcription and translation scripts; paths are **not** updated |
| `data/` | Everything the pipeline produced: `coptic/` (transcriptions, mapping), `pages/`, `chapters/`, `core/`, `scores/`, `teachings/`, `readings/`, `restored/`, `sections/`, `coordinates/`, `proposed_terms/`, `trusted_corrections/` and the root JSON/Markdown files |
| `data/v1_coptic_analysis/` | `scripts/coptic_validation.py` output that used to sit in the v1 tree: Greek-loanword and dialect statistics computed on the v2 Coptic. Coptic-derived, hence archived here |
| `docs/COPTIC_TRANSCRIPTION.md` | How the Coptic was transcribed |
| `source/` | OCR JSON of the German second-half PDF (Böhlig 1966), used only by v2 |

The page scans themselves are not archived: they are source data of the reading project and live in
`data/kephalaia/scans/` (git-ignored, restored from Drive).

## Paths

Docstrings in the scripts still say `output/projects/kephalaia_v2/…`; that tree is now
`archive/kephalaia_v2/data/…`. The path constants in the code have been updated. Scans are read from and
written to `data/kephalaia/scans/`.

## What was verified after the move (2026-12-10)

- `scripts/generate_book_v2_pdf.py` rebuilds the PDF offline (needs `reportlab`; about 25 s). The text of the
  rebuilt PDF is identical to a rebuild from the commit before the restructure. It differs from the tracked
  `The_Ancient_Word_v2.pdf` on pages 31–38 (footnote numbering and line breaks of the Coptic apparatus): the tracked
  PDF was built from slightly different data. Neither is "the right one".
- `build_chapter_index.py` and `stage_3a_chapters.py` run offline and reproduce the tracked `chapter_index.json` and
  `chapters/` byte for byte.
- The stages that call a model (`stage_1`, `stage_2`, `stage_4*`, `stage_5`, `stage_6`, `stage_8`, the
  `transcribe_*`/`translate_*` drivers) need an Azure AI Foundry key in `secrets/azure_openai.env` and the packages
  `anthropic`, `httpx`, `python-dotenv`, `pyyaml`, `pymupdf`. They were only checked for importing and for pointing at the
  right folders; their outputs were not re-generated and would not be identical.
