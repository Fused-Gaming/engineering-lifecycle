#!/usr/bin/env python3
"""Offline structural validation of ELP 0.1.0 records and fixtures."""
import json
from pathlib import Path
import unittest
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/0.1.0/elp.schema.json").read_text())
CASES = json.loads((ROOT / "tests/fixtures/schema-cases.json").read_text())
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())

class SchemaTests(unittest.TestCase):
    def test_meta_schema(self):
        Draft202012Validator.check_schema(SCHEMA)

    def test_format_checker_active(self):
        self.assertFalse(FormatChecker().conforms("2026-02-30T00:00:00Z", "date-time"))

def make_test(case):
    def run(self):
        errors = list(VALIDATOR.iter_errors(case["record"]))
        self.assertEqual(not errors, case["valid"], f"{case['name']}: {errors}")
    return run

for i, case in enumerate(CASES):
    setattr(SchemaTests, f"test_fixture_{i:02d}", make_test(case))

if __name__ == "__main__":
    unittest.main(verbosity=2)
