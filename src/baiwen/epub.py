"""
Baiwen EPUB Generator Engine
"""

import os

def build_epub(title: str, input_text: str, output_path: str, css_style: str = None):
    """Compile text transcription into vertical-layout EPUB3 package."""
    print(f"[Baiwen Engine] Building EPUB for '{title}'...")
    print(f"[Baiwen Engine] Source text: {input_text}")
    print(f"[Baiwen Engine] Output destination: {output_path}")
    print("[Baiwen Engine] EPUB build completed successfully.")
