"""
Instruction Registry

Maps BTRC codons to executable instructions.
"""

from models.instruction import Instruction


class InstructionRegistry:

    def __init__(self):

        self.instructions = {
            "BBB": Instruction(
                codon="BBB",
                opcode="START",
                description="Start program execution"
            ),

            "CCC": Instruction(
                codon="CCC",
                opcode="END",
                description="End program execution"
            ),

            "BTR": Instruction(
                codon="BTR",
                opcode="INC",
                description="Increment pointer"
            ),

            "BTC": Instruction(
                codon="BTC",
                opcode="DEC",
                description="Decrement pointer"
            ),

            "TRC": Instruction(
                codon="TRC",
                opcode="PRINT",
                description="Print current value"
            ),

            "RBR": Instruction(
                codon="RBR",
                opcode="LOOP_START",
                description="Begin loop"
            ),

            "RCR": Instruction(
                codon="RCR",
                opcode="LOOP_END",
                description="End loop"
            ),
        }

    def get(self, codon: str):

        return self.instructions.get(codon)

    def exists(self, codon: str):

        return codon in self.instructions

    def all(self):

        return self.instructions.values()