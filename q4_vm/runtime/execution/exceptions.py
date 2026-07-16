class ExecutionError(Exception):
    """Base execution exception."""
    pass


class UnknownOpcodeError(ExecutionError):
    """Raised when an unknown opcode is encountered."""
    pass