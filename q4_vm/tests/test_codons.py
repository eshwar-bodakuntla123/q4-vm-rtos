import unittest
import sys
from pathlib import Path


PROJECT_DIR = Path(__file__).parents[2]
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from q4_vm.language.codons import CODONS


class TestCodons(unittest.TestCase):

    def test_total_codons(self):
        self.assertEqual(len(CODONS), 64)

    def test_unique_codons(self):
        self.assertEqual(len(set(CODONS)), 64)

    def test_each_codon_length(self):
        for codon in CODONS:
            self.assertEqual(len(codon), 3)

    def test_valid_symbols(self):
        valid = {"B", "T", "R", "C"}

        for codon in CODONS:
            for symbol in codon:
                self.assertIn(symbol, valid)


if __name__ == "__main__":
    unittest.main()
