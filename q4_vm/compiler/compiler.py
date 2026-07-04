"""
AST -> Intermediate Representation Compiler
"""

from ir.ir_instruction import IRInstruction
from ir.ir_program import IRProgram


class Compiler:

    def compile(self, program):

        ir_program = IRProgram()

        for node in program.instructions:

            ir_instruction = IRInstruction(
                opcode=node.instruction.opcode
            )

            ir_program.add(ir_instruction)

        return ir_program