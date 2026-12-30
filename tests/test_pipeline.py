import unittest

from src.pipeline import retrieve_context


class PipelineTests(unittest.TestCase):

    def test_relevant_context(self):
        results = retrieve_context(
            "machine learning",
            "Cooking recipes today machine learning models",
            top_k=1,
            chunk_size=3,
            overlap=0
        )
        self.assertEqual(
            results[0]["text"],
            "machine learning models"
        )

    def test_empty_document(self):
        self.assertEqual(retrieve_context("AI", ""), [])

    def test_no_relevant_context(self):
        self.assertEqual(
            retrieve_context("Python", "Cooking recipes"),
            []
        )

    def test_invalid_chunk_size(self):
        with self.assertRaises(ValueError):
            retrieve_context("AI", "AI research", chunk_size=0)

    def test_invalid_top_k(self):
        with self.assertRaises(ValueError):
            retrieve_context("AI", "AI research", top_k=0)

    def test_case_insensitive_retrieval(self):
        results = retrieve_context("PYTHON", "Python programming")
        self.assertEqual(len(results), 1)


if __name__ == "__main__":
    unittest.main()
