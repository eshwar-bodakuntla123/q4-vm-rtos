"""
Generate all possible BTRC codons.

There are four symbols:
B - Begin
T - Time
R - Regenerate
C - Connect

Total combinations = 4³ = 64
"""

from itertools import product
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from q4_vm.models.codon import Codon

SYMBOLS = ("B", "T", "R", "C")


def generate_codons() -> list[Codon]:
    """
    Generate all 64 possible BTRC codons.
    """

    codons = []

    for combination in product(SYMBOLS, repeat=3):
        codons.append(
            Codon(
                value="".join(combination)
            )
        )

    return codons


CODONS = generate_codons()


def get_codon(value: str) -> Codon | None:
    """
    Return a Codon object by value.

    Example:
        get_codon("BBB")
    """

    for codon in CODONS:
        if codon.value == value:
            return codon

    return None


if __name__ == "__main__":

    print(f"Generated {len(CODONS)} Codons\n")

    for codon in CODONS:
        print(codon)