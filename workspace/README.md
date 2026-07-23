# Production Workspace (`workspace/`)

This directory contains local production assets used by the OCR and EPUB build tools.

## Subdirectory Structure:

- `raw_scans/`: Sourced high-resolution images (JPEG/PNG/TIFF) of original book pages.
- `transcriptions/`: Plain text (`.txt`) files containing OCR-processed and human-verified text.
- `outputs/`: Built EPUB3 files ready for transfer to e-ink readers.

> **Note**: Heavy scan image files, intermediate transcriptions, and compiled EPUB outputs in this folder are excluded from git version control via `.gitignore`.
