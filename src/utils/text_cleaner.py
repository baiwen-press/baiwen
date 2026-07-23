#!/usr/bin/env python3
"""
Baiwen Press Text Cleaner & Normalizer
Ensures text is stripped of extraneous punctuation and normalized for vertical grid alignment.
"""

def strip_punctuation(text: str) -> str:
    """Strip modern punctuation while preserving classical characters and line breaks."""
    modern_punct = "，。！？；：『』「」（）《》〈〉【】…"
    for p in modern_punct:
        text = text.replace(p, "")
    return text

if __name__ == "__main__":
    print("Baiwen Text Cleaner Utility")
