# Manichaean Analysis — Correspondential Reading Project

Reading the Manichaean texts through the correspondential lens — the same methodology applied to the [Nag Hammadi Library](https://github.com/kayna-of-light/nag-hammadi-analysis).

## Companion Repositories

This project is part of a multi-repository research framework:

| Repository | Purpose |
|---|---|
| **[literary-compilation](https://github.com/kayna-of-light/literary-compilation)** | The Divine Bricolage — research collection and synthesis across multiple channels, documenting what the data shows and how it connects |
| **[structured-data-analysis](https://github.com/kayna-of-light/structured-data-analysis)** | Empirical data analysis — NDE phenomenology, past-life memory, MallWorld dream data |
| **[nag-hammadi-analysis](https://github.com/kayna-of-light/nag-hammadi-analysis)** | Correspondential reading of the complete Nag Hammadi Library |
| **[proto-luke-reconstruction](https://github.com/kayna-of-light/proto-luke-reconstruction)** | Proto-Luke reconstruction — the Jamesian Protograph |

## Why Manichaeism?

Mani (216–274 CE) explicitly synthesized Zoroaster, Buddha, and Jesus — claiming to complete their "partial truths" in a universal religion. The Manichaean tradition is the **only historical religion to have been officially adopted by the Uyghur Khaganate** (762/763 CE), placing its scriptures physically in the cave libraries of "Great Tartary" — the Turfan/Turpan region that Swedenborg described as preserving the Ancient Word.

The Manichaean Psalm Book — a liturgical collection including the Psalms of Thomas — converges with Swedenborg's *Spiritual Diary* Entry 6077, where spirits from "Lesser Tartary" possess a "Divine Book" identified as "the Psalms of David." The German Turfan expeditions (1902–1914) recovered thousands of Manichaean manuscript fragments from exactly these caves.

This is not coincidence. This is the natural degree expressing the spiritual degree. The correspondential lens is applied because it organizes the data better than alternatives.

---

## What is in this repository

The main body of work is the *Kephalaia of the Teacher*, in three generations. Each lives in its own place and does not depend on the others' data.

| Work | What it is | Where | Status |
|---|---|---|---|
| **Coptic page reading** | The printed Coptic edition (Polotsky/Böhlig 1940; second half Böhlig 1966) read page by page from the scans, recorded as EpiDoc TEI with analysis layers | [`data/kephalaia/`](data/kephalaia/README.md), [`scripts/projects/kephalaia_reading/`](scripts/projects/kephalaia_reading/), [ledger](docs/KEPHALAIA_READING_LEDGER.md) | **Active.** The ledger holds the page status (168 of 282 pages were read on 2026-12-10) |
| **v1.0 / v1.1 — *The Ancient Word*** | English edition from Iain Gardner's translation: layers separated, lacunae restored by correspondential logic | [`scripts/projects/kephalaia/`](scripts/projects/kephalaia/), [`output/projects/kephalaia/`](output/projects/kephalaia/), [`output/pdfs/`](output/pdfs/) | Finished and reproducible — [how](docs/reproducing_editions.md), [pipeline](docs/kephalaia_v1_pipeline.md) |
| **v2.0 (archived)** | A Coptic-based edition built from a model's transcription of the scans | [`archive/kephalaia_v2/`](archive/kephalaia_v2/README.md) | **Unusable as a Coptic source** (the transcription is unreliable); kept for the record and still rebuildable |

Everything else that was tried on the way (the OCR pipelines, the Manual Reviewer site, the early analysis scripts) is in [`archive/`](archive/README.md) or was removed; the archive index says how to get it back.

Besides the Kephalaia there are the other Manichaean texts scraped or converted from OCR (`output/texts/`), the Šābuhragān cleaning (`output/projects/shabuhragan/`), the research notes in [`docs/research/`](docs/research/) and the structured [`findings/`](findings/schema.yaml).

## Repository layout

```
manichaean-analysis/
├── CLAUDE.md                  Editorial instructions: the correspondential lens and reading principles
├── data/
│   ├── kephalaia/             The reading project: epidoc/ (TEI), review/ (page images), scans/ (git-ignored),
│   │                          editorial_vocabulary.json — see data/kephalaia/README.md
│   └── *.pdf.json             OCR of the source PDFs (the PDFs themselves are git-ignored and mirrored to Drive)
├── scripts/
│   ├── projects/
│   │   ├── kephalaia/         v1 pipeline, stages 0–8 (English edition)
│   │   ├── kephalaia_reading/ Tools of the Coptic page reading
│   │   └── shabuhragan/       Šābuhragān project config + cleaning
│   ├── tools/                 PDF generators (v1.0, v1.1), PDF text comparison, scraper, shared base class, fonts
│   ├── glossary/              Coptic glossary (origin of the v1.1 corrections)
│   ├── project_config.py      Project configuration loader
│   ├── sync_artifacts_to_drive.py   Mirror of ignored data to Google Drive
│   └── check_git_artifact_sizes.py  Pre-push file-size check
├── output/
│   ├── pdfs/                  The Ancient Word v1.0 and v1.1
│   ├── projects/kephalaia/    Tracked data of the v1 pipeline (the source of v1.0/v1.1)
│   ├── projects/shabuhragan/  Cleaned text
│   └── texts/                 Raw markdown of the OCR'd source texts
├── findings/                  Correspondential findings (YAML) and their schema
├── docs/                      Reading ledger, edition reproduction, v1 pipeline, storage policy, research/
├── archive/                   Finished or superseded work, with an index (v2, early v1 analysis, scrapes)
└── environment.yml            Conda environment
```

Ignored but expected locally: `secrets/` (credentials), `cache/`, `temp/`, the source PDFs in `data/`, and the page scans in `data/kephalaia/scans/`.

## Setup

```bash
conda env create -f environment.yml
conda activate manichaean
```

The two v1 PDF generators embed Times New Roman from `C:\Windows\Fonts` and so run on Windows only.

### Credentials

Only the LLM stages of the v1 pipeline (stages 1, 2, 4–8) need credentials. Create `secrets/azure_openai.env`:

```env
# Azure OpenAI (GPT-5.2, used in stage 1 cleaning)
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key
AZURE_OPENAI_DEPLOYMENT=gpt-52

# Anthropic via Azure AI Foundry (Claude Opus 4.6, used in stages 2–8)
ANTHROPIC_ENDPOINT=https://your-foundry-endpoint
ANTHROPIC_API_KEY=your-key
ANTHROPIC_DEPLOYMENT=claude-opus-4-6
```

The Coptic page reading needs no credentials: it is done by an agent working from the page scans and the tools in `scripts/projects/kephalaia_reading/`.

## Reproducing the editions

[docs/reproducing_editions.md](docs/reproducing_editions.md) gives the commands and the verified results for v1.0, v1.1 and the archived v2.

## Scraping (gnosis.org texts)

The scraper writes to [`archive/gnosis_org_scrapes/`](archive/gnosis_org_scrapes/), one folder per category.

```bash
python scripts/tools/scrape_gnosis.py
python scripts/tools/scrape_gnosis.py --category parthian_hymns
python scripts/tools/scrape_gnosis.py --list-categories
python scripts/tools/scrape_gnosis.py --dry-run
```

## Artifact storage

Git retains the hard-to-reproduce results (LLM output, readings); scans, source PDFs and other rebuildable or third-party files are git-ignored and mirrored to Google Drive under `.git-data/manichaean-analysis/`. See [the storage policy](docs/artifact_storage.md). Before pushing, run `python scripts/check_git_artifact_sizes.py`.
