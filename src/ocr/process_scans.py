#!/usr/bin/env python3
"""
Baiwen Press OCR Process Tool
Processes raw book scans from workspace/raw_scans/ and performs vertical OCR text extraction.
"""

import sys
import os

def main():
    print("Baiwen Press Engine - OCR Scan Processor")
    print("Usage: python process_scans.py --input ../../workspace/raw_scans --output ../../workspace/transcriptions")

if __name__ == "__main__":
    main()
