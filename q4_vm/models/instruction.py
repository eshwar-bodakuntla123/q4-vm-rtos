from dataclasses import dataclass
from typing import Optional


@dataclass
class Codon:
    """
    Represents a single BTRC codon.
    """

    symbol: str                  # BBB
    opcode: Optional[str] = None  # START
    description: str = ""         # Starts program execution