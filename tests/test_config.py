import os
import unittest
from unittest.mock import patch

from src import config


class ConfigurationTests(unittest.TestCase):

    def test_explicit_bucket(self):
        with patch.dict(os.environ, {
            "FAISS_BUCKET": "custom-faiss-index"
        }, clear=True):
            self.assertEqual(
                config.get_storage_bucket(),
                "custom-faiss-index"
            )

    def test_default_bucket(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(config, "PROJECT_ID", "demo-project"):
                self.assertEqual(
                    config.get_storage_bucket(),
                    "demo-project-faiss-index"
                )

    def test_missing_project(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch.object(config, "PROJECT_ID", None):
                with self.assertRaises(config.ConfigurationError):
                    config.get_storage_bucket()

    def test_whitespace_normalization(self):
        with patch.dict(os.environ, {"TEST_VALUE": "  valid  "}):
            self.assertEqual(
                config.read_setting("TEST_VALUE"), "valid"
            )

    def test_missing_setting(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(
                config.read_setting("TEST_VALUE")
            )

    def test_default_setting(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(
                config.read_setting("TEST_VALUE", "default"),
                "default"
            )

    def test_invalid_configuration(self):
        with patch.object(config, "PROJECT_ID", None):
            with self.assertRaises(config.ConfigurationError):
                config.validate_config()

    def test_valid_configuration(self):
        with patch.multiple(
            config,
            PROJECT_ID="demo-project",
            REGION="us-central1",
            EMBEDDING_MODEL="test-embedding",
            LLM_MODEL="test-model"
        ):
            self.assertIsNone(config.validate_config())


if __name__ == "__main__":
    unittest.main()
