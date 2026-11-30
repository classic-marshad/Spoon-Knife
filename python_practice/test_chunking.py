import unittest

from chunking import split_text


class TestTextChunking(unittest.TestCase):
    def test_normal_chunking(self):
        result = split_text("HelloWorld", 5)
        self.assertEqual(result, ["Hello", "World"])

    def test_partial_final_chunk(self):
        result = split_text("Hello", 2)
        self.assertEqual(result, ["He", "ll", "o"])

    def test_empty_text(self):
        result = split_text("", 5)
        self.assertEqual(result, [])

    def test_zero_chunk_size(self):
        with self.assertRaises(ValueError):
            split_text("Hello", 0)

    def test_negative_chunk_size(self):
        with self.assertRaises(ValueError):
            split_text("Hello", -2)

    def test_text_shorter_than_chunk_size(self):
        result = split_text("Hello", 10)
        self.assertEqual(result, ["Hello"])


if __name__ == "__main__":
    unittest.main()