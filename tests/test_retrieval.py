import unittest

from src.retrieval import tokenize, rank_chunks


class RetrievalTests(unittest.TestCase):

    def test_tokenization(self):
        self.assertEqual(
            tokenize("Hello, WORLD!"),
            ["hello", "world"]
        )

    def test_relevant_ranking(self):
        results = rank_chunks(
            "machine learning",
            ["cooking recipes", "machine learning"]
        )
        self.assertEqual(results[0]["index"], 1)
        self.assertAlmostEqual(results[0]["score"], 1.0)

    def test_no_matches(self):
        self.assertEqual(
            rank_chunks("python", ["cooking"]), []
        )

    def test_empty_query(self):
        self.assertEqual(rank_chunks(" ", ["hello"]), [])

    def test_empty_chunks(self):
        self.assertEqual(rank_chunks("hello", []), [])

    def test_blank_document(self):
        self.assertEqual(rank_chunks("hello", [" "]), [])

    def test_top_k(self):
        results = rank_chunks(
            "AI", ["AI", "AI research"], top_k=1
        )
        self.assertEqual(len(results), 1)

    def test_deterministic_order(self):
        results = rank_chunks("AI", ["AI", "AI"])
        self.assertEqual(
            [item["index"] for item in results], [0, 1]
        )

    def test_invalid_top_k(self):
        for value in (0, -1, True, 1.5):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    rank_chunks("AI", ["AI"], value)

    def test_invalid_query(self):
        with self.assertRaises(TypeError):
            rank_chunks(None, ["AI"])


if __name__ == "__main__":
    unittest.main()
