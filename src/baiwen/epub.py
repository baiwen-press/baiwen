"""
Baiwen EPUB Packaging Engine
Builds spec-compliant EPUB3 eBooks with vertical layout grid stylesheets.
"""

import os
import zipfile
from pathlib import Path

DEFAULT_CSS = """/**
 * Baiwen Press Vertical Layout Grid Template
 */
@namespace epub "http://www.idpf.org/2007/ops";

:root {
  --bw-font-family: "Noto Serif CJK TC", "Source Han Serif TC", "Songti TC", serif;
  --bw-line-height: 2.0;
  --bw-character-spacing: 0.15em;
}

html {
  writing-mode: vertical-rl;
  -webkit-writing-mode: vertical-rl;
  text-orientation: mixed;
  -webkit-text-orientation: mixed;
  font-family: var(--bw-font-family);
  height: 100%;
}

body {
  margin: 2em 1.5em;
  line-height: var(--bw-line-height);
  letter-spacing: var(--bw-character-spacing);
  text-align: justify;
}

p {
  text-indent: 2em;
  margin: 0;
}
"""

def build_epub(title: str, input_text_path: str, output_path: str, css_style_path: str = None) -> str:
    """
    Compile text transcription into a vertical-layout EPUB3 package.
    """
    print(f"[Baiwen Engine] Building vertical EPUB for '{title}'...")

    # Load text content
    if os.path.exists(input_text_path):
        with open(input_text_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    else:
        lines = ["(無內文)"]

    # Load or fallback CSS
    if css_style_path and os.path.exists(css_style_path):
        with open(css_style_path, "r", encoding="utf-8") as f:
            css_content = f.read()
    else:
        css_content = DEFAULT_CSS

    # Build paragraph HTML
    paragraphs_html = "\n".join([f"    <p>{line.strip()}</p>" for line in lines if line.strip()])

    # XHTML Document
    xhtml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-Hant" lang="zh-Hant">
<head>
  <meta charset="utf-8"/>
  <title>{title}</title>
  <link rel="stylesheet" type="text/css" href="styles/vertical_grid.css"/>
</head>
<body>
  <h1>{title}</h1>
{paragraphs_html}
</body>
</html>"""

    # Container XML
    container_xml = """<?xml version="1.0"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>"""

    # OPF Package Document with page-progression-direction="rtl" for vertical Chinese
    opf_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="pub-id" version="3.0">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="pub-id">urn:uuid:baiwen-{hash(title) & 0xffffffff:08x}</dc:identifier>
    <dc:title>{title}</dc:title>
    <dc:language>zh-Hant</dc:language>
    <meta property="dcterms:modified">2026-07-23T00:00:00Z</meta>
  </metadata>
  <manifest>
    <item id="style" href="styles/vertical_grid.css" media-type="text/css"/>
    <item id="chapter1" href="text.xhtml" media-type="application/xhtml+xml"/>
  </manifest>
  <spine page-progression-direction="rtl">
    <itemref idref="chapter1"/>
  </spine>
</package>"""

    # Ensure output directory exists
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)

    # Write EPUB Zip container
    with zipfile.ZipFile(output_path, "w") as zf:
        # mimetype must be stored uncompressed as the first entry in EPUB
        zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", container_xml, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", opf_content, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/styles/vertical_grid.css", css_content, compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/text.xhtml", xhtml_content, compress_type=zipfile.ZIP_DEFLATED)

    print(f"[Baiwen Engine] Successfully generated EPUB deliverable at: {output_path}")
    return output_path
