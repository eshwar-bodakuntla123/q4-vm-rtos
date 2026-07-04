"""
BTRC Parser

Converts validated tokens into a Program AST.
"""

from language.instruction_registry import InstructionRegistry
from syntax_tree.program import Program
from syntax_tree.instruction_node import InstructionNode


class Parser:

    def __init__(self):
        self.registry = InstructionRegistry()

    def parse(self, tokens):
        """
        Convert validated tokens into a Program AST.
        """

        program = Program()

        for token in tokens:

            instruction = self.registry.get(token)

            if instruction is None:
                raise ValueError(f"Unknown instruction: {token}")

            node = InstructionNode(instruction)

            program.add_instruction(node)

        return program