# Archive

Work that is finished, superseded or unreliable, kept so that it stays reproducible and readable.
Nothing in the active repo imports from here.

| Folder | What it is | Status |
|---|---|---|
| [`kephalaia_v2/`](kephalaia_v2/README.md) | The Coptic-based *Ancient Word* v2 pipeline, its data and PDF, and the Coptic analysis once stored in the v1 tree | **Not usable as text.** Built from an unreliable model transcription of the Coptic; kept for reproducibility. Superseded by `data/kephalaia/epidoc/` |
| [`v1_legacy/`](v1_legacy/README.md) | Early English-based analysis scripts and the dropped "correct" stage | Superseded, paths not maintained |
| [`gnosis_org_scrapes/`](gnosis_org_scrapes/) | Raw HTML/text scrapes from gnosis.org | Source material |
| [`book_of_giants_dump.txt`](book_of_giants_dump.txt) | Text dump of Henning's *The Book of the Giants* (BSOAS 1943) | Source material |

## Removed rather than archived

The OCR pipeline (`kephalaia_ocr`, `kephalaia_ocr_v2`, `manual_reviewer_ingest`), the **Manual Reviewer** web site
(`manual_reviewer/`) and their eight Claude skills were an attempt to recover the Coptic by clustering printed glyphs
and reviewing them in a browser. The page-by-page reading replaced them, so they were deleted in the restructure of
2026-12-10 instead of being moved here. Everything is recoverable:

```text
git checkout pre-restructure-2026-12-10 -- manual_reviewer scripts/projects/kephalaia_ocr output/projects/kephalaia_ocr
```

(The tag `pre-restructure-2026-12-10` is the last commit before the restructure. Large ignored files — OCR images and the
reviewer database — are not in git; they are in the Google Drive mirror, see
[`docs/artifact_storage.md`](../docs/artifact_storage.md).)
