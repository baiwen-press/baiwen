# Baiwen Press Engine (`baiwen`)

> **Core Engine & CLI Tooling Suite for Baiwen Press (白文書局)**  
> *Reviving authentic, vertical-layout, unpunctuated classical Chinese texts for modern e-ink reading environments.*

---

## 📜 Manifesto & Architecture

**Baiwen Press (白文書局)** produces authentic vertical-layout e-ink publications of classical Chinese texts (*Baiwen*, 白文).

The `baiwen` repository serves strictly as the **Engine & Tooling Suite**. It provides CLI commands, vertical layout CSS templates, OCR transformation pipelines, and EPUB packaging utilities. **Individual book projects** (e.g. `baiwen-press/shiji`, `baiwen-press/lunyu`) exist as separate repositories containing a `baiwen.toml` configuration file, invoking `baiwen` CLI tools to build their deliverables.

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

## 📖 Building & Previewing Sample Books (with Foliate)

Every book repository defines its title and metadata in `baiwen.toml`. You can build a sample vertical EPUB ebook by pointing `baiwen build` to the book directory:

### 1. Build Sample Book via CLI (Config-Driven)
```bash
# Build the sample book using its baiwen.toml configuration
baiwen build tests/fixtures/sample_book
```
*(Generated EPUB deliverable will be saved at `tests/fixtures/sample_book/builds/sample_lunyu.epub`)*

### 2. Inspect & Read with Foliate
```bash
# Open EPUB in Foliate
foliate tests/fixtures/sample_book/builds/sample_lunyu.epub
```

---

## 🚀 CLI Usage Commands

### 1. Initialize a New Book Repository Project
```bash
baiwen init-book shiji
```
Creates a standardized book repository folder containing `scans/`, `transcriptions/`, `builds/`, and `baiwen.toml`.

### 2. Run Scan OCR Processing
```bash
cd shiji
baiwen ocr
```

### 3. Build Vertical EPUB Ebook (Reads `baiwen.toml`)
```bash
# Run inside book directory
baiwen build

# Or pass path to book directory
baiwen build /path/to/book_repo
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
│       ├── config.py          # `baiwen.toml` configuration loader
│       ├── cleaner.py         # Text normalization & punctuation remover
│       ├── epub.py            # EPUB compilation engine
│       └── ocr.py             # OCR scan processor
├── styles/                    # Global vertical grid CSS design system
│   └── vertical_grid.css
├── tests/                     # Unit and integration test suite
│   └── fixtures/sample_book/  # Sample book project fixture with `baiwen.toml`
└── pyproject.toml             # Python CLI package definition
```

---

## 🛡️ Contributing & Development Workflow

All contributions and updates to the `baiwen` engine repository must be submitted via **Pull Requests**. Direct commits to `main` are restricted via GitHub branch protection rules.

---

## 📄 License

MIT License © Baiwen Press.
