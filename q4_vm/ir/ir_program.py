"""
Intermediate Representation Program
"""

from dataclasses import dataclass, field

from ir.ir_instruction import IRInstruction


@dataclass
class IRProgram:

    instructions: list[IRInstruction] = field(default_factory=list)

    def add(self, instruction: IRInstruction):
        self.instructions.append(instruction)