class Registers:
    def __init__(self, count: int = 8) -> None:
        self._values = {f"R{i}": 0 for i in range(count)}

    def reset(self) -> None:
        for name in self._values:
            self._values[name] = 0

    def read(self, name: str) -> int:
        self._validate(name)
        return self._values[name.upper()]

    def write(self, name: str, value: int) -> None:
        self._validate(name)
        self._values[name.upper()] = int(value)

    def snapshot(self) -> dict[str, int]:
        return dict(self._values)

    def _validate(self, name: str) -> None:
        if name.upper() not in self._values:
            raise KeyError(f"Unknown register: {name}")
