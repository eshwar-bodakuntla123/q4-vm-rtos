"""
Instruction Model

Represents an executable BTRC instruction.
"""

from dataclasses import dataclass


@dataclass
class Instruction:
    """
    Represents a compiled instruction.
    """

    codon: str
    opcode: str
    description: str = ""

    def __str__(self) -> str:
        return f"{self.codon} -> {self.opcode}"