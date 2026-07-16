"""
AST Instruction Node
"""

from dataclasses import dataclass

from models.instruction import Instruction


@dataclass
class InstructionNode:
    """
    Represents one instruction inside the AST.
    """

    instruction: Instruction

    @property
    def opcode(self) -> str:
        return self.instruction.opcode