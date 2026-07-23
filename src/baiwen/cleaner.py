"""
Baiwen Text Normalization & Punctuation Stripping Utility
"""

def strip_punctuation(text: str) -> str:
    """Strip modern punctuation to preserve authentic unpunctuated Baiwen text."""
    modern_punct = "，。！？；：『』「」（）《》〈〉【】…"
    for p in modern_punct:
        text = text.replace(p, "")
    return text
