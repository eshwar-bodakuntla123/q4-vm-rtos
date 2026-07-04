import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import unittest

from q4_vm.language.codons import CODONS, get_codon


class TestCodons(unittest.TestCase):

    def test_total_codons(self):
        self.assertEqual(len(CODONS), 64)

    def test_unique_codons(self):
        values = [c.value for c in CODONS]
        self.assertEqual(len(values), len(set(values)))

    def test_length(self):
        for codon in CODONS:
            self.assertEqual(len(codon.value), 3)

    def test_lookup(self):
        codon = get_codon("BBB")

        self.assertIsNotNone(codon)
        self.assertEqual(codon.value, "BBB")

    def test_invalid_lookup(self):
        self.assertIsNone(get_codon("XYZ"))


if __name__ == "__main__":
    unittest.main()