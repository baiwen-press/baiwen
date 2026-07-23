import unittest
import tempfile
import os
import shutil
from baiwen.config import load_config

class TestConfig(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_load_config_defaults(self):
        cfg = load_config(self.test_dir)
        self.assertEqual(cfg["title"], "無標題古籍")
        self.assertEqual(cfg["layout"], "vertical-rl")

    def test_load_config_file_parsing(self):
        config_file = os.path.join(self.test_dir, "baiwen.toml")
        with open(config_file, "w", encoding="utf-8") as f:
            f.write('title = "孟子選"\nlayout = "vertical-rl"\ntext = "transcriptions/mengzi.txt"\n')
        
        cfg = load_config(config_file)
        self.assertEqual(cfg["title"], "孟子選")
        self.assertEqual(cfg["layout"], "vertical-rl")
        self.assertTrue(cfg["text"].endswith("transcriptions/mengzi.txt"))

if __name__ == "__main__":
    unittest.main()
