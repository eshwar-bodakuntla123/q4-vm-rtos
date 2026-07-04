import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import unittest

from q4_vm.models.instruction import Instruction


class TestInstructionModel(unittest.TestCase):

    def test_instruction(self):

        instruction = Instruction(
            codon="BBB",
            opcode="START",
            description="Start execution"
        )

        self.assertEqual(instruction.codon, "BBB")
        self.assertEqual(instruction.opcode, "START")
        self.assertEqual(instruction.description, "Start execution")


if __name__ == "__main__":
    unittest.main()