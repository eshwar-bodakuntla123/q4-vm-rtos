"""
Codon Model

Represents a single BTRC codon.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Codon:
    """
    Represents one BTRC codon.

    Example:
        BBB
        BTR
        CCC
    """

    value: str
    opcode: Optional[str] = None
    description: str = ""

    def __str__(self):
        return self.value