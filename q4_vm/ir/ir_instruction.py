"""
Intermediate Representation Instruction
"""

from dataclasses import dataclass


@dataclass
class IRInstruction:
    opcode: str
    operand: str | None = None

    def __str__(self):
        if self.operand:
            return f"{self.opcode} {self.operand}"
        return self.opcode