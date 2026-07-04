"""
BTRC Validator

Validates BTRC tokens before compilation.
"""

VALID_SYMBOLS = {"B", "T", "R", "C"}


class ValidationError(Exception):
    """Raised when the BTRC source is invalid."""
    pass


class Validator:

    def validate(self, tokens: list[str]) -> None:
        """Validate a list of BTRC tokens."""

        if not tokens:
            raise ValidationError("Program is empty.")

        for index, token in enumerate(tokens, start=1):

            if len(token) != 3:
                raise ValidationError(
                    f"Token {index}: '{token}' must contain exactly 3 characters."
                )

            for ch in token:
                if ch not in VALID_SYMBOLS:
                    raise ValidationError(
                        f"Token {index}: Invalid symbol '{ch}' in '{token}'."
                    )