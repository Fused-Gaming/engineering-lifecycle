#!/usr/bin/env python3
"""Offline planning checks; never calls GitHub or modifies the source tree."""
import copy
import importlib.util
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
if not __debug__:
    raise SystemExit("Validation requires Python assertions enabled")
spec = importlib.util.spec_from_file_location("planning_sync", ROOT / "scripts/sync-planning.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
BASELINE = copy.deepcopy(sync.M)

class LocalValidation(unittest.TestCase):
    def setUp(self):
        sync.M = copy.deepcopy(BASELINE)

    def tearDown(self):
        sync.M = copy.deepcopy(BASELINE)

    def test_planning(self):
        sync.validate()

    def test_duplicate_id(self):
        sync.M["issues"][1]["id"] = sync.M["issues"][0]["id"]
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_unknown_dependency(self):
        sync.M["issues"][0]["body"] = "Dependencies: ELP-999."
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_cycle(self):
        item = sync.M["issues"][0]
        item["body"] = "Dependencies: " + item["id"] + "."
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_unknown_label(self):
        sync.M["issues"][0]["plannedLabels"].append("unknown:label")
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_duplicate_assignment(self):
        sync.M["milestones"][0]["children"].append(sync.M["milestones"][0]["children"][0])
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_missing_assignment(self):
        sync.M["milestones"][0]["children"].pop()
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_invalid_parent(self):
        child = next(x for x in sync.M["issues"] if x.get("parent"))
        child["parent"] = child["number"]
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_parent_cycle(self):
        epic = next(x for x in sync.M["issues"] if x["id"] == "EPIC-07")
        epic["parent"] = epic["number"]
        with self.assertRaises(AssertionError):
            sync.validate()

    def test_publication_protection(self):
        package = json.loads((ROOT / "package.json").read_text())
        self.assertIs(package.get("private"), True)

    def test_no_actions_workflows(self):
        workflows = ROOT / ".github/workflows"
        self.assertFalse(any(p.is_file() and p.suffix.lower() in {".yml", ".yaml"} for p in workflows.rglob("*")))

if __name__ == "__main__":
    unittest.main(verbosity=2)
