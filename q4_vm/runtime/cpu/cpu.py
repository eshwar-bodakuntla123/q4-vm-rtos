from q4_vm.runtime.cpu.registers import Registers
from q4_vm.runtime.memory.memory import Memory


class CPU:
    def __init__(self, memory_size: int = 256) -> None:
        self.registers = Registers()
        self.memory = Memory(memory_size)
        self.pc = 0
        self.halted = False
        self.output: list[int] = []

    def reset(self) -> None:
        self.registers.reset()
        self.memory.clear()
        self.pc = 0
        self.halted = False
        self.output.clear()

    def jump(self, address: int) -> None:
        self.pc = address

    def advance(self) -> None:
        self.pc += 1

    def halt(self) -> None:
        self.halted = True
