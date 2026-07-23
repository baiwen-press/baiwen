# Baiwen Press (白文書局) — Engine

> **Reviving authentic, vertical-layout, unpunctuated classical Chinese texts for modern e-ink reading environments.**

---

## 📜 Manifesto (宣言)

**Baiwen Press (白文書局)** was founded on a simple yet uncompromising principle: classical Chinese literature should be experienced in its original, uninterrupted form.

For centuries, ancient texts were written and read vertically, without modern punctuation or Westernized formatting conventions. The unpunctuated text (*Baiwen*, 白文) invites deep engagement, requiring the reader to grasp rhythm, sentence pauses (*Judou*, 句讀), and semantic context naturally.

Modern e-ink readers offer an unprecedented medium for digital typography. However, existing digital editions often impose horizontal reflow, modern simplified punctuation, or inadequate layout templates. **Baiwen Press** bridges this divide by engineering specialized tooling to scan, transcribe, format, and publish classical Chinese texts into beautifully rendered vertical EPUBs optimized for e-ink devices (Kindle, Kobo, Boox, etc.).

---

## 🏗️ Repository Architecture

This repository (`baiwen`) serves as the core processing engine and production workflow for all Baiwen Press titles.

```
baiwen/
├── docs/                      # Technical documentation & standardized publication prefaces
│   └── technical_preface_draft.md
├── src/                       # Core engine scripts & utilities
│   ├── ocr/                   # Optical character recognition & scan processing
│   ├── epub/                  # EPUB compilation & container building tools
│   └── utils/                 # Text normalization & vertical grid utilities
├── styles/                    # Global CSS design system for vertical grid typography
│   └── vertical_grid.css
└── workspace/                 # Local production workspace (git-ignored raw assets & builds)
    ├── raw_scans/             # Sourced high-resolution book page scans
    ├── transcriptions/        # Transcribed & OCR-processed text files
    └── outputs/               # Compiled vertical EPUB deliverables
```

---

## ⚙️ Core Pipeline Overview

1. **Source Acquisition (`workspace/raw_scans/`)**
   High-resolution digital scans are acquired from historical archives, libraries, and woodblock prints (*Keben*, 刻本).

2. **OCR & Transcription (`src/ocr/` -> `workspace/transcriptions/`)**
   Automated vision models perform vertical layout analysis and line-by-line character recognition, producing clean unpunctuated text.

3. **Vertical Grid Rendering (`styles/vertical_grid.css`)**
   Custom typography engine applies CSS vertical writing modes (`writing-mode: vertical-rl`) with strict character grid alignment tailored to e-ink screen refresh dynamics and hardware rendering capabilities.

4. **EPUB Packaging (`src/epub/` -> `workspace/outputs/`)**
   Packaging engine compiles standardized EPUB3 containers ready for distribution to e-reader devices.

---

## 📖 Standardized Note on the Text

Every volume published by Baiwen Press includes a standardized "Note on the Text" (*出版說明*). A draft outline of this note can be reviewed at [`docs/technical_preface_draft.md`](docs/technical_preface_draft.md).

---

## 🛡️ License & Standards

All tooling and documentation in this engine repository are licensed under the MIT License.
Text sourcing and digitizations adhere to public domain and open culture preservation principles.
