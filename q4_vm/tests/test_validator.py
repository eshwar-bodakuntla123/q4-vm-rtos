import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
import unittest

from q4_vm.compiler.validator import Validator, ValidationError


class TestValidator(unittest.TestCase):

    def setUp(self):
        self.validator = Validator()

    def test_valid_program(self):
        self.validator.validate([
            "BBB",
            "BTR",
            "TRC",
            "CCC"
        ])

    def test_invalid_symbol(self):
        with self.assertRaises(ValidationError):
            self.validator.validate([
                "BBB",
                "XYZ",
                "CCC"
            ])

    def test_invalid_length(self):
        with self.assertRaises(ValidationError):
            self.validator.validate([
                "BBBB"
            ])

    def test_empty_program(self):
        with self.assertRaises(ValidationError):
            self.validator.validate([])


if __name__ == "__main__":
    unittest.main()