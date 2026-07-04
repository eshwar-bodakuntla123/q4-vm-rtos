import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import unittest

from q4_vm.language.instruction_registry import InstructionRegistry


class TestInstructionRegistry(unittest.TestCase):

    def setUp(self):

        self.registry = InstructionRegistry()

    def test_start(self):

        instruction = self.registry.get("BBB")

        self.assertEqual(instruction.opcode, "START")

    def test_end(self):

        instruction = self.registry.get("CCC")

        self.assertEqual(instruction.opcode, "END")

    def test_unknown(self):

        self.assertIsNone(self.registry.get("XYZ"))


if __name__ == "__main__":
    unittest.main()