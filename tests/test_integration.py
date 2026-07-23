"""
Integration Test Suite for Baiwen Press Engine Commands
Tests end-to-end workflow on sample dummy book project fixtures.
"""

import unittest
import tempfile
import os
import shutil
import zipfile
from pathlib import Path
from baiwen.cli import init_book
from baiwen.ocr import process_scans
from baiwen.epub import build_epub

class TestEngineIntegration(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.fixtures_dir = os.path.join(os.path.dirname(__file__), "fixtures", "sample_book")

    def tearDown(self):
        shutil.rmtree(self.temp_dir)

    def test_full_book_production_lifecycle(self):
        # 1. Test init-book command
        book_repo = os.path.join(self.temp_dir, "lunyu")
        init_book(book_repo)

        self.assertTrue(os.path.exists(os.path.join(book_repo, "baiwen.toml")))
        self.assertTrue(os.path.isdir(os.path.join(book_repo, "scans")))
        self.assertTrue(os.path.isdir(os.path.join(book_repo, "transcriptions")))
        self.assertTrue(os.path.isdir(os.path.join(book_repo, "builds")))

        # 2. Test OCR command using sample scan fixture
        scan_source = os.path.join(self.fixtures_dir, "scans")
        ocr_target = os.path.join(book_repo, "transcriptions")
        process_scans(scan_source, ocr_target)

        # 3. Test EPUB build command using sample transcription fixture
        sample_text = os.path.join(self.fixtures_dir, "transcriptions", "main.txt")
        epub_output = os.path.join(book_repo, "builds", "lunyu.epub")
        
        generated_epub = build_epub("論語選", sample_text, epub_output)
        
        # 4. Verify EPUB deliverable structure
        self.assertTrue(os.path.exists(generated_epub))
        self.assertTrue(zipfile.is_zipfile(generated_epub))

        with zipfile.ZipFile(generated_epub, "r") as zf:
            namelist = zf.namelist()
            self.assertIn("mimetype", namelist)
            self.assertIn("META-INF/container.xml", namelist)
            self.assertIn("OEBPS/content.opf", namelist)
            self.assertIn("OEBPS/styles/vertical_grid.css", namelist)
            self.assertIn("OEBPS/text.xhtml", namelist)

            # Check mimetype content
            mimetype_bytes = zf.read("mimetype")
            self.assertEqual(mimetype_bytes, b"application/epub+zip")

            # Check XHTML vertical text content
            xhtml_text = zf.read("OEBPS/text.xhtml").decode("utf-8")
            self.assertIn("論語選", xhtml_text)
            self.assertIn("子曰學而時習之不亦說乎", xhtml_text)
            self.assertIn("styles/vertical_grid.css", xhtml_text)

            # Check OPF page-progression-direction="rtl"
            opf_text = zf.read("OEBPS/content.opf").decode("utf-8")
            self.assertIn('page-progression-direction="rtl"', opf_text)

if __name__ == "__main__":
    unittest.main()
