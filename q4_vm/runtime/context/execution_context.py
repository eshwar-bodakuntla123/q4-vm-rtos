"""
Execution Context

Holds the runtime state of the virtual machine.
"""

from runtime.memory.memory import Memory
from runtime.cpu.registers import Registers


class ExecutionContext:

    def __init__(self):
        self.memory = Memory()
        self.registers = Registers()
        self.output_buffer = []

    def reset(self):
        self.memory.reset()
        self.registers.reset()
        self.output_buffer.clear()