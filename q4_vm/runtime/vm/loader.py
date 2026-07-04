from pathlib import Path


class Loader:
    def load(self, path: str | Path) -> list[str]:
        source = Path(path).read_text(encoding="utf-8")
        lines = []

        for raw_line in source.splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if line:
                lines.append(line)

        return lines
