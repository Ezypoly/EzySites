---
description: One public repository with every Ezy build, from EzyVoice Dictation and Ezy Cursor to Key Cast, Screenshot Frame, Image Sorter and the settings migrator.
---

# Releases

Every Ezy tool is published in one public repository, so there is a single place
to download any build, old or new:

**[Ezy Releases on GitHub](https://github.com/Ezypoly/Ezy-Releases/releases)**

The source code stays in private repositories; the download repository carries
only the archives, each with a `SHA256SUMS.txt` next to it.

## How the releases are named

Every tool keeps its own tags in that repository, so the list mixes them:

| Tool | Release tag |
| --- | --- |
| EzyVoice Dictation | `ezyvoice-v*` |
| Ezy Cursor | `ezycursor-v*` |
| Ezy Key Cast | `ezykeycast-v*` |
| Ezy Screenshot Frame | `ezyscreenshotframe-v*` |
| Ezy Image Sorter | `ezyimagesorter-v*` |
| Ezy CG Soft Migrator | `ezycgsoftmigrator-v*` |

Older builds stay in the same list and keep working through their permanent
download links.

## Updates

EzyVoice Dictation, Ezy Cursor, Ezy Key Cast and Ezy Screenshot Frame check this
repository for a newer build and update themselves after verifying the SHA-256 of
the download, so an installed copy rarely needs a manual download again. Turn the
check off in each tool's settings or tray menu.

## Verifying a download

Each release carries `SHA256SUMS.txt` beside the archive. On Windows PowerShell:

```powershell
Get-FileHash .\EzyCursor-v7.1.0-win-x64.zip -Algorithm SHA256
```

Compare the result with the line for that file in `SHA256SUMS.txt`.
