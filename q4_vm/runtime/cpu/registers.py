"""
CPU Registers
"""

class Registers:
    """Register file exposing `read(name)` and `write(name, value)` for R0..R7.
    """

    def __init__(self, count: int = 8) -> None:
        self._count = count
        self._regs: dict[str, int] = {f"R{i}": 0 for i in range(count)}

    def reset(self) -> None:
        for k in self._regs:
            self._regs[k] = 0

    def read(self, name: str) -> int:
        if name not in self._regs:
            raise KeyError(f"Unknown register: {name}")
        return self._regs[name]

    def write(self, name: str, value: int) -> None:
        if name not in self._regs:
            raise KeyError(f"Unknown register: {name}")
        self._regs[name] = int(value)

    def dump(self) -> dict:
        return dict(self._regs)