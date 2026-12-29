"""Unit tests for environment parsing in config.py."""

import os
import unittest
from unittest.mock import patch

from config import _env_bool, _env_int


class EnvironmentParsingTests(unittest.TestCase):
    def test_boolean_accepts_common_true_values(self):
        for value in ("true", "TRUE", "1", "yes", "On"):
            with self.subTest(value=value), patch.dict(os.environ, {"TEST_FLAG": value}):
                self.assertTrue(_env_bool("TEST_FLAG"))

    def test_boolean_accepts_common_false_values(self):
        for value in ("false", "FALSE", "0", "no", "Off"):
            with self.subTest(value=value), patch.dict(os.environ, {"TEST_FLAG": value}):
                self.assertFalse(_env_bool("TEST_FLAG", default=True))

    def test_boolean_rejects_unknown_values(self):
        with patch.dict(os.environ, {"TEST_FLAG": "sometimes"}):
            with self.assertRaisesRegex(ValueError, "TEST_FLAG must be a boolean"):
                _env_bool("TEST_FLAG")

    def test_integer_uses_default_when_unset(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(_env_int("TEST_NUMBER", 6), 6)

    def test_integer_parses_and_checks_bounds(self):
        with patch.dict(os.environ, {"TEST_NUMBER": " 42 "}):
            self.assertEqual(_env_int("TEST_NUMBER", 6, maximum=100), 42)
        with patch.dict(os.environ, {"TEST_NUMBER": "0"}):
            with self.assertRaisesRegex(ValueError, "at least 1"):
                _env_int("TEST_NUMBER", 6)
        with patch.dict(os.environ, {"TEST_NUMBER": "65536"}):
            with self.assertRaisesRegex(ValueError, "at most 65535"):
                _env_int("TEST_NUMBER", 6, maximum=65535)

    def test_integer_rejects_non_numeric_values(self):
        with patch.dict(os.environ, {"TEST_NUMBER": "six"}):
            with self.assertRaisesRegex(ValueError, "must be an integer"):
                _env_int("TEST_NUMBER", 6)


if __name__ == "__main__":
    unittest.main()
