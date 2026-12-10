# Early Kephalaia work (v1 tree) — archived

Scripts and output from the first iterations of the English-based analysis. None of the published
editions (v1.0, v1.1) needs them, and none of them runs from here without edits: they were written for
an older layout (`output/cleaned`, `output/analysis`, `output/texts/...`) that no longer exists, and
the paths have **not** been updated.

| Path | Content |
|---|---|
| `scripts/kephalaia_layer_analysis.py`, `kephalaia_core_recovery.py`, `kephalaia_paragraph_recovery.py`, `kephalaia_layer_analysis_v4.py`, `register_analysis.py` | Successive vocabulary-based layer/register analyses of Gardner's English, each superseded by the next and finally by `scripts/projects/kephalaia/stage_*` |
| `scripts/reconstruct_substrate.py` | First model-assisted substrate reconstruction |
| `scripts/clean_page_breaks.py`, `generate_layer1_pdf.py`, `generate_reading_pdf.py` | Helper and early PDF generators |
| `scripts/stage_7_correct.py.bak` | The dropped "apply review corrections" stage; its output is in `corrected/` |
| `corrected/` | Checkpoints of that stage (`after_finding_NNN.md`, 15 files). Not read by any PDF generator |
| `docs/SCRIPT_AUDIT.md` | The audit that documents the inputs and outputs of these scripts |

For the live v1 pipeline see `scripts/projects/kephalaia/` and
[`docs/reproducing_editions.md`](../../docs/reproducing_editions.md).
