import pathlib
import unittest


README = pathlib.Path(__file__).resolve().parent.parent / "README.md"


class TestReadme(unittest.TestCase):
    def test_reconstruction_spelling(self):
        text = README.read_text()
        self.assertNotIn("reonctruction", text)
        self.assertIn("video tokenizer reconstruction", text)


