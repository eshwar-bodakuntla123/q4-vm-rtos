import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


import unittest

from q4_vm.runtime.memory.memory import Memory


class TestMemory(unittest.TestCase):

    def test_write_and_read(self):

        memory = Memory()

        memory.write(0, 10)

        self.assertEqual(memory.read(0), 10)

    def test_reset(self):

        memory = Memory()

        memory.write(5, 99)

        memory.reset()

        self.assertEqual(memory.read(5), 0)


if __name__ == "__main__":
    unittest.main()