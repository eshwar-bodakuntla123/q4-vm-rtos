"""
Program AST
"""

from dataclasses import dataclass, field

from syntax_tree.instruction_node import InstructionNode


@dataclass
class Program:
    """
    Root node of the AST.
    """

    instructions: list[InstructionNode] = field(default_factory=list)

    def add_instruction(self, node: InstructionNode):
        self.instructions.append(node)