"""
CPU Registers
"""

from dataclasses import dataclass


@dataclass
class Registers:
    """
    Represents the CPU register set.
    """

    pc: int = 0          # Program Counter
    dp: int = 0          # Data Pointer
    acc: int = 0         # Accumulator
    flags: int = 0       # Status Flags

    def reset(self):
        self.pc = 0
        self.dp = 0
        self.acc = 0
        self.flags = 0

    def dump(self):
        return {
            "PC": self.pc,
            "DP": self.dp,
            "ACC": self.acc,
            "FLAGS": self.flags,
        }