"""
Bytecode Generator

Converts Intermediate Representation (IR)
into executable bytecode instructions.
"""

from vm_bytecode.opcode import Opcode
from vm_bytecode.instruction import BytecodeInstruction
from vm_bytecode.program import BytecodeProgram


class BytecodeGenerator:

    OPCODE_MAP = {
        "START": Opcode.START,
        "END": Opcode.END,
        "INC": Opcode.INC,
        "DEC": Opcode.DEC,
        "PRINT": Opcode.PRINT,
        "LOOP_START": Opcode.LOOP_START,
        "LOOP_END": Opcode.LOOP_END,
    }

    def generate(self, ir_program):

        program = BytecodeProgram()

        for instruction in ir_program.instructions:

            opcode = self.OPCODE_MAP.get(instruction.opcode)

            if opcode is None:
                raise ValueError(
                    f"Unknown opcode: {instruction.opcode}"
                )

            program.add(
                BytecodeInstruction(opcode)
            )

        return program