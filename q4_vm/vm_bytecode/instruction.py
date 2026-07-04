from dataclasses import dataclass

from vm_bytecode.opcode import Opcode


@dataclass
class BytecodeInstruction:

    opcode: Opcode
    operand: int | None = None

    def __str__(self):

        if self.operand is not None:
            return f"{self.opcode.name} {self.operand}"

        return self.opcode.name