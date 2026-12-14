"""Run: python -m unittest discover -s tests -p 'test_*.py'."""
import unittest

from tools.slop_writing import candidates


def tags(name, text):
    return [r["pattern"] for r in candidates(name, text)]


class SlopWritingTests(unittest.TestCase):
    def test_exact_case_folded(self):
        self.assertEqual(tags("README.md", "Use a lamp, BUT RATHER a different one."), ["but rather"])

    def test_contrast(self):
        self.assertEqual(tags("README.md", "This is not a lamp, but a mirror."), ["not X, but Y"])

    def test_overlap(self):
        self.assertEqual(tags("README.md", "This is not a lamp, but rather a mirror."), ["but rather", "not X, but Y"])

    def test_additive(self):
        self.assertEqual(tags("README.md", "This is not only a lamp, but a mirror too."), [])

    def test_plain_caveat(self):
        self.assertEqual(tags("README.md", "Escape leaves fullscreen but does not return to the opening screen."), [])

    def test_wrapping_and_paragraph_boundary(self):
        self.assertEqual(tags("README.md", "This is not a lamp,\nbut a mirror."), ["not X, but Y"])
        self.assertEqual(tags("README.md", "This is not a lamp.\n\nBut a mirror is nearby."), [])

    def test_skip_fenced_code_and_comments(self):
        self.assertEqual(tags("README.md", "~~~\nnot a lamp, but a mirror\n~~~\n<!-- but rather -->"), [])

    def test_html_and_script_are_separate(self):
        rows = list(candidates("draft.html", "<p>Not a lamp, <b>but</b> a mirror.</p><script>const copy = 'but rather';</script>"))
        self.assertEqual([(r["source"], r["pattern"]) for r in rows], [("html-text", "not X, but Y"), ("script-source", "but rather")])
