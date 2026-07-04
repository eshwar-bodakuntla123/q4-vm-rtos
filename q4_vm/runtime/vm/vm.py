from pathlib import Path

from q4_vm.runtime.cpu.cpu import CPU
from q4_vm.runtime.cpu.instruction import Instruction
from q4_vm.runtime.vm.decoder import Decoder
from q4_vm.runtime.vm.executor import Executor
from q4_vm.runtime.vm.loader import Loader


class VirtualMachine:
    def __init__(self, memory_size: int = 256) -> None:
        self.cpu = CPU(memory_size)
        self.loader = Loader()
        self.decoder = Decoder()
        self.executor = Executor()
        self.program: list[Instruction] = []

    def load_program(self, path: str | Path) -> None:
        self.cpu.reset()
        lines = self.loader.load(path)
        self.program = [self.decoder.decode(line) for line in lines]

    def run(self, max_cycles: int = 1000) -> list[int]:
        cycles = 0
        while not self.cpu.halted:
            if self.cpu.pc < 0 or self.cpu.pc >= len(self.program):
                raise RuntimeError(f"Program counter out of range: {self.cpu.pc}")
            if cycles >= max_cycles:
                raise TimeoutError("VM exceeded maximum cycle count")

            instruction = self.program[self.cpu.pc]
            self.executor.execute(self.cpu, instruction)
            cycles += 1

        return list(self.cpu.output)
