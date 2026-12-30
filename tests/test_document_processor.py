import unittest

from src.document_processor import normalize_text, chunk_text


class DocumentProcessorTests(unittest.TestCase):

    def test_normalization(self):
        self.assertEqual(
            normalize_text("  Hello\n\tworld  "),
            "Hello world"
        )

    def test_empty_document(self):
        self.assertEqual(chunk_text("   "), [])

    def test_short_document(self):
        self.assertEqual(chunk_text("Hello world"), ["Hello world"])

    def test_overlapping_chunks(self):
        self.assertEqual(
            chunk_text("one two three four five", 3, 1),
            ["one two three", "three four five"]
        )

    def test_exact_boundary(self):
        self.assertEqual(
            chunk_text("one two three", 3, 1),
            ["one two three"]
        )

    def test_no_overlap(self):
        self.assertEqual(
            chunk_text("one two three", 2, 0),
            ["one two", "three"]
        )

    def test_invalid_chunk_size(self):
        for size in (0, -1, True, 1.5):
            with self.subTest(size=size):
                with self.assertRaises(ValueError):
                    chunk_text("hello", size, 0)

    def test_invalid_overlap(self):
        for overlap in (-1, 3, True, 1.5):
            with self.subTest(overlap=overlap):
                with self.assertRaises(ValueError):
                    chunk_text("hello", 3, overlap)

    def test_invalid_document(self):
        with self.assertRaises(TypeError):
            normalize_text(None)

    def test_unicode_content(self):
        self.assertEqual(
            normalize_text("  తెలుగు  日本語  "),
            "తెలుగు 日本語"
        )


if __name__ == "__main__":
    unittest.main()
