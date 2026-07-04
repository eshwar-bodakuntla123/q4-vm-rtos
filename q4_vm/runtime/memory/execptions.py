class MemoryError(Exception):
    """Base memory exception."""
    pass


class InvalidMemoryAddress(MemoryError):
    """Raised when an invalid memory address is accessed."""
    pass