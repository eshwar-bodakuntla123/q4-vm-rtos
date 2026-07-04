class Allocator:
    def __init__(self, memory_size: int) -> None:
        self.memory_size = memory_size
        self._next_address = 0
        self._allocations: dict[int, int] = {}

    def allocate(self, size: int) -> int:
        if size <= 0:
            raise ValueError("Allocation size must be positive")
        if self._next_address + size > self.memory_size:
            raise MemoryError("Out of VM memory")

        start = self._next_address
        self._allocations[start] = size
        self._next_address += size
        return start

    def free(self, address: int) -> None:
        self._allocations.pop(address, None)

    def allocated_blocks(self) -> dict[int, int]:
        return dict(self._allocations)
