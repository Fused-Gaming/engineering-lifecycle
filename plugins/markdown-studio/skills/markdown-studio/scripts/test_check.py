import unittest
from check import check

class CheckerTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(check("# Title\n## Section\n```python\n# ignored\n```\n"), [])
    def test_unclosed(self):
        self.assertEqual(check("```mermaid\nflowchart TD")[0]["code"], "UNCLOSED_FENCE")
    def test_heading(self):
        self.assertEqual(check("# Title\n### Skipped")[0]["code"], "HEADING_SKIP")
    def test_alt(self):
        self.assertEqual(check("![](image.png)")[0]["code"], "EMPTY_IMAGE_ALT_REVIEW")
    def test_nested_fence(self):
        self.assertEqual(check("````md\n```\n````"), [])

if __name__ == "__main__":
    unittest.main()
