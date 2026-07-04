import unittest
import sys
from pathlib import Path
PROJECT_DIR = Path(__file__).parents[2]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))
from q4_vm.compiler.tokenizer import Tokenizer


class TestTokenizer(unittest.TestCase):

    def setUp(self):
        self.tokenizer = Tokenizer()

    def test_tokenize(self):

        source = """
BBB
BTR
TRC
CCC
"""

        expected = [
            "BBB",
            "BTR",
            "TRC",
            "CCC"
        ]

        self.assertEqual(
            self.tokenizer.tokenize(source),
            expected
        )


if __name__ == "__main__":
    unittest.main()