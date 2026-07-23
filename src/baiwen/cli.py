"""
Baiwen Press CLI Entrypoint
"""

import argparse
import sys
import os
from baiwen.ocr import process_scans
from baiwen.epub import build_epub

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
        f.write(f'title = "{repo_name}"\nlayout = "vertical-rl"\nlanguage = "zh-Hant"\n')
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
    build_parser = subparsers.add_parser("build", help="Compile transcription text into vertical EPUB")
    build_parser.add_argument("--title", required=True, help="Book title")
    build_parser.add_argument("--text", default="./transcriptions/main.txt", help="Source text file")
    build_parser.add_argument("--output", default="./builds/output.epub", help="Output EPUB path")

    args = parser.parse_args()

    if args.command == "init-book":
        init_book(args.name)
    elif args.command == "ocr":
        process_scans(args.scans, args.output)
    elif args.command == "build":
        build_epub(args.title, args.text, args.output)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
