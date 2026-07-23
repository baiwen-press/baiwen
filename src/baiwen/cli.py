"""
Baiwen Press CLI Entrypoint
"""

import argparse
import sys
import os
from baiwen.ocr import process_scans
from baiwen.epub import build_epub
from baiwen.config import load_config

def init_book(repo_name: str):
    """Scaffold a new standalone book repository directory structure."""
    print(f"[Baiwen Engine] Initializing new book repository project: {repo_name}")
    dirs = ["scans", "transcriptions", "builds"]
    for d in dirs:
        target = os.path.join(repo_name, d)
        os.makedirs(target, exist_ok=True)
        print(f"  Created directory: {target}")
    
    config_file = os.path.join(repo_name, "baiwen.toml")
    with open(config_file, "w", encoding="utf-8") as f:
        title_name = os.path.basename(os.path.normpath(repo_name))
        f.write(
            f'title = "{title_name}"\n'
            f'layout = "vertical-rl"\n'
            f'language = "zh-Hant"\n'
            f'text = "transcriptions/main.txt"\n'
            f'output = "builds/{title_name}.epub"\n'
        )
    print(f"  Created book config: {config_file}")
    print(f"[Baiwen Engine] Book repository '{repo_name}' scaffolded successfully.")

def main():
    parser = argparse.ArgumentParser(
        prog="baiwen",
        description="Baiwen Press Engine - CLI tooling for vertical-layout e-ink book production."
    )
    subparsers = parser.add_subparsers(dest="command", help="Sub-commands")

    # init-book
    init_parser = subparsers.add_parser("init-book", help="Initialize a new standalone book project repository")
    init_parser.add_argument("name", help="Name of the book repository (e.g. shiji)")

    # ocr
    ocr_parser = subparsers.add_parser("ocr", help="Process raw page scans into text transcriptions")
    ocr_parser.add_argument("--scans", default="./scans", help="Directory containing raw image scans")
    ocr_parser.add_argument("--output", default="./transcriptions", help="Output directory for text transcriptions")

    # build
    build_parser = subparsers.add_parser("build", help="Compile book project into vertical EPUB using baiwen.toml")
    build_parser.add_argument("book_dir", nargs="?", default=".", help="Path to book project directory or baiwen.toml (default: current directory)")
    build_parser.add_argument("--title", help="Override book title from config")
    build_parser.add_argument("--text", help="Override source text file path")
    build_parser.add_argument("--output", help="Override output EPUB path")

    args = parser.parse_args()

    if args.command == "init-book":
        init_book(args.name)
    elif args.command == "ocr":
        process_scans(args.scans, args.output)
    elif args.command == "build":
        cfg = load_config(args.book_dir)
        title = args.title or cfg.get("title")
        text_path = args.text or cfg.get("text")
        output_path = args.output or cfg.get("output")
        build_epub(title, text_path, output_path)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
