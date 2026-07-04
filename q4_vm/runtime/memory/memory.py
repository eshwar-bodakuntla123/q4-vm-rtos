"""
Q4 Virtual Memory

Implements the 30,000-cell memory described in the
Q4/BTRC architecture.
"""
from runtime.memory.execptions import InvalidMemoryAddress



class Memory:

    DEFAULT_SIZE = 30000

    def __init__(self, size=DEFAULT_SIZE):

        self.size = size
        self.cells = [0] * size

    def _validate(self, address):

        if address < 0 or address >= self.size:
            raise InvalidMemoryAddress(
                f"Invalid memory address: {address}"
            )

    def read(self, address):

        self._validate(address)

        return self.cells[address]

    def write(self, address, value):

        self._validate(address)

        self.cells[address] = value

    def reset(self):

        self.cells = [0] * self.size

    def dump(self, start=0, end=10):

        self._validate(start)
        self._validate(end - 1)

        return self.cells[start:end]