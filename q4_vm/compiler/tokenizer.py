"""
BTRC Tokenizer

Responsible for converting raw BTRC source code
into a list of instruction tokens.
"""

from pathlib import Path


class Tokenizer:
    """Converts BTRC source code into tokens."""

    def tokenize(self, source: str) -> list[str]:
        """
        Convert raw source into instruction tokens.

        Example
        -------
        Input:
            BBB
            BTR
            TRC
            CCC

        Output:
            ['BBB', 'BTR', 'TRC', 'CCC']
        """

        tokens = []

        for line in source.splitlines():

            line = line.strip()

            if not line:
                continue

            tokens.extend(line.split())

        return tokens

    def tokenize_file(self, file_path: str) -> list[str]:
        """Read a .btrc file and tokenize it."""

        source = Path(file_path).read_text(encoding="utf-8")

        return self.tokenize(source)