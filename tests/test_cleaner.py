import unittest
from baiwen.cleaner import strip_punctuation

class TestCleaner(unittest.TestCase):
    def test_strip_punctuation(self):
        sample_punctuated = "子曰：「學而時習之，不亦說乎！有朋自遠方來，不亦樂乎？」"
        expected = "子曰學而時習之不亦說乎有朋自遠方來不亦樂乎"
        result = strip_punctuation(sample_punctuated)
        self.assertEqual(result, expected)

    def test_strip_punctuation_preserves_clean_text(self):
        sample_clean = "天命之謂性率性之謂道修道之謂教"
        result = strip_punctuation(sample_clean)
        self.assertEqual(result, sample_clean)

    def test_strip_punctuation_empty_string(self):
        self.assertEqual(strip_punctuation(""), "")

if __name__ == "__main__":
    unittest.main()
