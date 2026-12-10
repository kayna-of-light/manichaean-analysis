# data/kephalaia — the Coptic page reading

Everything the page-by-page reading of the printed Coptic *Kephalaia* needs and produces. The method is in the
[skill](../../.claude/skills/kephalaia-page-reading/SKILL.md), the decisions and status in the
[ledger](../../docs/KEPHALAIA_READING_LEDGER.md), the tools in
[`scripts/projects/kephalaia_reading/`](../../scripts/projects/kephalaia_reading/).

| Folder / file | Content | In git |
|---|---|---|
| `epidoc/keph_pNNN.xml` | The reading of edition page NNN as EpiDoc TEI (one file per page read) | yes |
| `review/keph_pNNN.jpg` | Review image of that page: the scan next to the rendered reading | yes |
| `scans/keph_pNNN.jpg` | The page scans (edition pages 10–291) — the only authority for the reading | **no** (git-ignored) |
| `editorial_vocabulary.json` | Controlled vocabulary for the editorial statements (German notes are encoded, never transcribed) | yes |

Rebuildable layers and the line-aligned print go to `output/projects/kephalaia_reading/` (git-ignored); see the skill.

## The scans

`scans/` holds 283 files: `keph_p010.jpg` … `keph_p291.jpg` and `keph_p244_cont.jpg`. They come from two source PDFs
in `data/` (also git-ignored):

| Pages | Source | Size |
|---|---|---|
| 10–244 (l. 1–20 of p. 244) | the first-half edition (Polotsky/Böhlig 1940, Stuttgart) | **1553×2258** |
| `244_cont` (p. 244 from l. 21) and 245–291 | *Kephalaia, Zweite Hälfte* (Lieferung 11/12, Böhlig 1966) | **1700×2200** |

The two volumes have different image sizes. The reading tools assume the first-volume size; the ledger (§2) records
what has to change before p. 244 is read.

### Restoring the scans

The scans are not tracked. They are mirrored on Google Drive
(folder `1OIO3H2-nzmgHsSnNAEXyrDRmsL7BaEwi`, exact file names) and can also be rendered again from the source PDFs
(200 dpi), from the repository root:

```bash
python archive/kephalaia_v2/scripts/extract_kephalaia_pages.py              # pp. 10–244, first-half PDF
python archive/kephalaia_v2/scripts/extract_kephalaia_zweite_halfte.py      # 244_cont and pp. 245–291
```

Both read the PDFs from `data/` and write into `scans/`. Checked on 2026-12-10: the second-half pages come out
byte-identical to the stored scans, and the first-half pages pixel-identical (the JPEG bytes differ).
