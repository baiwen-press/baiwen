import unittest
from baiwen.epub import build_epub

class TestEPUB(unittest.TestCase):
    def test_build_epub_execution(self):
        # Verify function executes cleanly without exceptions
        try:
            build_epub("史記", "/tmp/dummy.txt", "/tmp/dummy.epub")
        except Exception as e:
            self.fail(f"build_epub raised an unexpected exception: {e}")

if __name__ == "__main__":
    unittest.main()
