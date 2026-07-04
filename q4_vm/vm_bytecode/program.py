from dataclasses import dataclass, field

from vm_bytecode.instruction import BytecodeInstruction


@dataclass
class BytecodeProgram:

    instructions: list[BytecodeInstruction] = field(default_factory=list)

    def add(self, instruction):
        self.instructions.append(instruction)