import unittest
import tempfile
import os
import shutil
from baiwen.cli import init_book

class TestCLI(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_init_book_scaffolding(self):
        repo_name = os.path.join(self.test_dir, "shiji")
        init_book(repo_name)
        
        self.assertTrue(os.path.isdir(os.path.join(repo_name, "scans")))
        self.assertTrue(os.path.isdir(os.path.join(repo_name, "transcriptions")))
        self.assertTrue(os.path.isdir(os.path.join(repo_name, "builds")))
        self.assertTrue(os.path.isfile(os.path.join(repo_name, "baiwen.toml")))

        with open(os.path.join(repo_name, "baiwen.toml"), "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn('title =', content)
            self.assertIn('layout = "vertical-rl"', content)

if __name__ == "__main__":
    unittest.main()
