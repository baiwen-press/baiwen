# Baiwen Press Engine (`baiwen`)

> **Core Engine & CLI Tooling Suite for Baiwen Press (白文書局)**  
> *Reviving authentic, vertical-layout, unpunctuated classical Chinese texts for modern e-ink reading environments.*

---

## 📜 Manifesto & Architecture

**Baiwen Press (白文書局)** produces authentic vertical-layout e-ink publications of classical Chinese texts (*Baiwen*, 白文).

The `baiwen` repository serves strictly as the **Engine & Tooling Suite**. It provides CLI commands, vertical layout CSS templates, OCR transformation pipelines, and EPUB packaging utilities. **Individual book projects** (e.g. `baiwen-press/shiji`, `baiwen-press/lunyu`) exist as separate repositories that invoke `baiwen` CLI tools to build their deliverables.

---

## ⚙️ Installation & Tooling

```bash
# Clone engine repository
git clone https://github.com/baiwen-press/baiwen.git
cd baiwen

# Install in editable mode
pip install -e .
```

---

## 🚀 CLI Usage

### 1. Initialize a New Book Repository Project
```bash
baiwen init-book shiji
```
Creates a standardized book repository folder containing `scans/`, `transcriptions/`, `builds/`, and `baiwen.toml`.

### 2. Run Scan OCR Processing
```bash
cd shiji
baiwen ocr --scans ./scans --output ./transcriptions
```

### 3. Build Vertical EPUB Ebook
```bash
baiwen build --title "史記" --text ./transcriptions/main.txt --output ./builds/shiji.epub
```

---

## 📁 Repository Structure

```
baiwen/
├── docs/                      # Technical documentation & standardized prefaces
│   └── technical_preface_draft.md
├── src/                       # Baiwen CLI tool source code
│   └── baiwen/
│       ├── cli.py             # Main CLI entrypoint (`baiwen`)
│       ├── cleaner.py         # Text normalization & punctuation remover
│       ├── epub.py            # EPUB compilation engine
│       └── ocr.py             # OCR scan processor
├── styles/                    # Global vertical grid CSS design system
│   └── vertical_grid.css
└── pyproject.toml             # Python CLI package definition
```

---

## 🛡️ Contributing & Development Workflow

All contributions and updates to the `baiwen` engine repository must be submitted via **Pull Requests**. Direct commits to `main` are restricted via GitHub branch protection rules.

---

## 📄 License

MIT License © Baiwen Press.
