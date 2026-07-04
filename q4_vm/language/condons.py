"""
Generate all possible BTRC codons.

A codon consists of exactly three symbols selected from:
B = Begin
T = Time
R = Regenerate
C = Connect

Total codons = 4³ = 64
"""

from itertools import product

SYMBOLS = ("B", "T", "R", "C")


def generate_codons() -> list[str]:
    """
    Generate all 64 BTRC codons.

    Example:
        BBB
        BBT
        BBR
        BBC
        ...
        CCC
    """
    return ["".join(codon) for codon in product(SYMBOLS, repeat=3)]


CODONS = generate_codons()


if __name__ == "__main__":
    print(f"Total Codons: {len(CODONS)}\n")

    for codon in CODONS:
        print(codon)