import sys
from pathlib import Path


PACKAGE_DIR = Path(__file__).parents[1]
PROJECT_DIR = Path(__file__).parents[2]

for path in (PROJECT_DIR, PACKAGE_DIR):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
