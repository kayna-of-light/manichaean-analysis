# Artifact Storage

Storage follows provenance, not the directory name. An `output/` file may be an
expensive model response, a human correction, or a cheap deterministic derivative.
Git retains the first two and excludes known rebuildable products. The Drive mirror
is an additional safety copy of both retained and ignored data, not evidence that a
particular local file has already been backed up.

## What Git Keeps

- Final Ancient Word publication PDFs in `output/pdfs/` (`The_Ancient_Word_v1.0.pdf`,
	`The_Ancient_Word_v1.1.pdf`). These are published deliverables even though the PDF
	generators can rebuild them. Temporary `*_tmp.pdf` builds remain ignored.
- Source OCR JSON and captured source text, including `data/*.pdf.json` and
	`output/texts/`. A new OCR service call or a new download need not reproduce them.
- The LLM results of the v1 pipeline under `output/projects/kephalaia/` (cleaned
	chapters, corpus metadata, core extractions, restorations, reviews, the
	correspondence lexicon and the book structure). They cannot be regenerated
	identically and are the source of v1.0 and v1.1.
- The Coptic page reading: `data/kephalaia/epidoc/` (the TEI readings),
	`data/kephalaia/review/` (review images) and `data/kephalaia/editorial_vocabulary.json`.
- The whole `archive/` tree, including the archived v2 data. Its Coptic is unusable
	as text, but the files are kept so v2 stays reproducible.

## What Git Excludes

The root `.gitignore` uses product-specific patterns, not a blanket `output/`,
`*.json`, or image exclusion. New or unclassified output remains eligible for Git
until its provenance is established.

| Excluded product | Where it comes from |
|---|---|
| `data/*.pdf` (the source PDFs) | Restored from the Drive mirror |
| `data/kephalaia/scans/*.jpg` (page scans) | Restored from Drive, or re-rendered from the source PDFs with the two extractors in `archive/kephalaia_v2/scripts/` (see `data/kephalaia/README.md`) |
| `output/projects/kephalaia/analysis/chapters/*.json` | `scripts/projects/kephalaia/stage_3_score.py` (offline, deterministic) |
| Other `output/pdfs/*.pdf` and temporary `*_tmp.pdf` builds | The PDF generators in `scripts/tools/` |
| `output/projects/kephalaia_reading/` (layers and line-aligned print) | `scripts/projects/kephalaia_reading/layers.py` and `render_print.py` from the TEI |
| `output/projects/kephalaia_ocr*/`, `output/projects/kephalaia_manual_reviewer/`, `manual_reviewer/` | Removed work (OCR pipelines and the Manual Reviewer site); only local leftovers can exist. Recoverable from the git tag `pre-restructure-2026-12-10`, and the ignored bulk data from the Drive mirror |

For the rebuild commands of every edition and the verified results, see
[reproducing_editions.md](reproducing_editions.md). Do not rerun LLM stages to rebuild
deterministic derivatives.

## Before Pushing

Check the entire unpublished history, not just the current working tree:

```powershell
python scripts/check_git_artifact_sizes.py
```

The default range is `origin/main..HEAD`. Use `--base <published-ref>` and
`--head <local-ref>` when checking another branch. The check exits nonzero for any
blob over 100 MiB, including a blob added in one commit and deleted in a later
one. Blobs over 50 MiB produce warnings. The total shown is uncompressed blob
size, not the pack size sent to GitHub. This is an explicit check, not an installed
Git hook; run it before each push.

Adding an ignore rule does not remove already-committed files. If unpublished
history contains an ignored generated file, rewrite the introducing commit (and
its local descendants) rather than adding a deletion-only commit. Preserve local
files, uncommitted work, and recovery refs before rewriting. Never rewrite
published history or push recovery refs as part of routine artifact cleanup.

## Drive Mirror and Recovery

The default repository sync mirrors `output/` and `data/` to:

```text
My Drive/.git-data/manichaean-analysis/output/
My Drive/.git-data/manichaean-analysis/data/
```

`data/` includes the source PDFs and the page scans in `data/kephalaia/scans/`. The Kephalaia scans are also kept in the
Drive folder `1OIO3H2-nzmgHsSnNAEXyrDRmsL7BaEwi` that the scheduled reading task downloads from.

> **Removed work still on Drive.** The OCR pipelines and the Manual Reviewer site were removed from the repository on
> 2026-12-10, but their ignored bulk data (`output/projects/kephalaia_ocr*/`, `manual_reviewer/data/`) is still in the
> Drive mirror. If those folders are deleted locally and the mirror is then run *with confirmation of remote deletes*
> (`DELETE_REMOTE` or `--yes`), the Drive copies are deleted too. Run with `--no-delete`, or take an `--archive` first,
> unless the data is really meant to go.

Run the mirror from the repository root:

```powershell
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py
```

The script reuses the working Google Drive OAuth client and token from the sibling `literary-compilation/secrets/` folder. Set `LITERARY_COMPILATION_SECRETS` or pass `--oauth-client` / `--oauth-token` if the secrets live elsewhere. It creates missing Drive folders, uploads missing or changed files, skips files that already match by checksum, and deletes remote files that no longer exist locally after confirmation. The default sync includes `output/` and `data/` when present; a clean checkout without generated local folders skips those missing default sources. Use `--source output` or `--source data` for a targeted single-folder sync.

Normal sync is a true local-to-Drive mirror. If the script finds remote files that are not present locally, it prints a warning and requires typing `DELETE_REMOTE` before deleting them. Use `--yes` for an already-reviewed non-interactive run, or `--no-delete` for upload/update-only behavior.

For a fast complete safety backup, create and upload a single archive:

```powershell
New-Item -ItemType Directory -Force temp/gdrive_archives
tar -czf temp/gdrive_archives/manichaean-analysis-output-YYYYMMDD.tar.gz output
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --archive temp/gdrive_archives/manichaean-analysis-output-YYYYMMDD.tar.gz
```

Archive uploads go to:

```text
My Drive/.git-data/manichaean-analysis/archives/
```

For full `output/` disaster recovery, use the archive. The archive is the complete safety copy; the per-file `output/` mirror is useful for targeted restores, but it can lag if a full mirror pass did not finish.

Restore the latest Drive archive into the repository root:

```powershell
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --restore-archive --retries 12
```

Restore a specific Drive archive by name:

```powershell
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --restore-archive manichaean-analysis-output-YYYYMMDD.tar.gz --retries 12
```

If the archive was downloaded manually, extract it into the repository root:

```powershell
tar -xzf temp/gdrive_archives/manichaean-analysis-output-YYYYMMDD.tar.gz
```

Verify a local archive has been fully restored:

```powershell
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --verify-archive temp/gdrive_archives/manichaean-analysis-output-YYYYMMDD.tar.gz
```

Useful options:

```powershell
# Compare local files to the Drive mirror without changing anything
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --status --source output --retries 12

# Preview without uploading. The limit applies per source folder.
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --dry-run --limit 10

# Sync only one source folder
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --source data --retries 12

# After reviewing the warning, confirm remote cleanup non-interactively
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --yes --retries 12

# Upload/update only, without deleting remote extras
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --no-delete --retries 12

# Retry harder on flaky network connections
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --retries 12
```

To restore the Drive mirror into a fresh clone:

```powershell
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --restore --retries 12
```

This restores the per-file mirrors (`output/` and `data/`). For complete generated `output/` recovery, prefer `--restore-archive` unless a verified full per-file mirror is known to exist.

Restore creates or updates local files from Drive. It does not delete local extras unless explicitly requested:

```powershell
conda run -n literary-compilation python scripts/sync_artifacts_to_drive.py --restore --prune-local --retries 12
```

When `--prune-local` finds local files missing from Drive, it requires typing `DELETE_LOCAL` before deleting them. Use `--dry-run` first to preview restore or cleanup actions.

Git keeps source code, scripts, findings, documentation, and the research data
listed above. Rebuild excluded deterministic products from retained inputs or
restore their saved copies from Drive when needed. Keep the complete Drive mirror
for the source PDFs and page scans that are not in Git.

Large source artifacts that exceed GitHub's warning threshold should also be stored in Drive rather than committed directly. Use `--archive` for one-off preservation when a source OCR dump is too large for normal Git history.
