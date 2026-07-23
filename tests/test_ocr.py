import unittest
from baiwen.ocr import process_scans

class TestOCR(unittest.TestCase):
    def test_process_scans_execution(self):
        # Verify function executes cleanly without exceptions
        try:
            process_scans("/tmp/dummy_scans", "/tmp/dummy_transcriptions")
        except Exception as e:
            self.fail(f"process_scans raised an unexpected exception: {e}")

if __name__ == "__main__":
    unittest.main()
