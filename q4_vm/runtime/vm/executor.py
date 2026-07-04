from q4_vm.runtime.cpu.cpu import CPU
from q4_vm.runtime.cpu.instruction import Instruction, OpCode


class Executor:
    def execute(self, cpu: CPU, instruction: Instruction) -> None:
        opcode = instruction.opcode
        operands = instruction.operands

        if opcode == OpCode.LOAD:
            self._expect(operands, 2)
            cpu.registers.write(operands[0], int(operands[1]))
            cpu.advance()
        elif opcode == OpCode.MOV:
            self._expect(operands, 2)
            cpu.registers.write(operands[0], cpu.registers.read(operands[1]))
            cpu.advance()
        elif opcode == OpCode.ADD:
            self._expect(operands, 2)
            value = cpu.registers.read(operands[0]) + cpu.registers.read(operands[1])
            cpu.registers.write(operands[0], value)
            cpu.advance()
        elif opcode == OpCode.SUB:
            self._expect(operands, 2)
            value = cpu.registers.read(operands[0]) - cpu.registers.read(operands[1])
            cpu.registers.write(operands[0], value)
            cpu.advance()
        elif opcode == OpCode.JMP:
            self._expect(operands, 1)
            cpu.jump(int(operands[0]))
        elif opcode == OpCode.JZ:
            self._expect(operands, 2)
            if cpu.registers.read(operands[0]) == 0:
                cpu.jump(int(operands[1]))
            else:
                cpu.advance()
        elif opcode == OpCode.PRINT:
            self._expect(operands, 1)
            value = cpu.registers.read(operands[0])
            cpu.output.append(value)
            print(value)
            cpu.advance()
        elif opcode == OpCode.HALT:
            self._expect(operands, 0)
            cpu.halt()
        else:
            raise ValueError(f"Unhandled opcode: {opcode}")

    def _expect(self, operands: tuple[str, ...], count: int) -> None:
        if len(operands) != count:
            raise ValueError(f"Expected {count} operands, got {len(operands)}")
