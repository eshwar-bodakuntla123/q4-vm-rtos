import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import unittest

from q4_vm.compiler.parser import Parser


class TestParser(unittest.TestCase):

    def setUp(self):

        self.parser = Parser()

    def test_parser(self):

        tokens = [
            "BBB",
            "BTR",
            "TRC",
            "CCC"
        ]

        instructions = self.parser.parse(tokens)

        self.assertEqual(len(instructions), 4)
        self.assertEqual(instructions[0].opcode, "START")
        self.assertEqual(instructions[1].opcode, "INC")
        self.assertEqual(instructions[2].opcode, "PRINT")
        self.assertEqual(instructions[3].opcode, "END")

    def test_unknown_instruction(self):

        with self.assertRaises(ValueError):

            self.parser.parse(["XYZ"])


if __name__ == "__main__":
    unittest.main()