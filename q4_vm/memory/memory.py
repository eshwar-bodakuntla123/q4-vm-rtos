class Memory:
    def __init__(self, size: int = 256) -> None:
        if size <= 0:
            raise ValueError("Memory size must be positive")
        self._cells = [0] * size

    @property
    def size(self) -> int:
        return len(self._cells)

    def clear(self) -> None:
        for index in range(len(self._cells)):
            self._cells[index] = 0

    def read(self, address: int) -> int:
        self._validate(address)
        return self._cells[address]

    def write(self, address: int, value: int) -> None:
        self._validate(address)
        self._cells[address] = int(value)

    def _validate(self, address: int) -> None:
        if address < 0 or address >= len(self._cells):
            raise IndexError(f"Memory address out of range: {address}")
