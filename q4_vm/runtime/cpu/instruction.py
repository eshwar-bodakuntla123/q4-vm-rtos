from dataclasses import dataclass
from enum import Enum


class OpCode(str, Enum):
    LOAD = "LOAD"
    MOV = "MOV"
    ADD = "ADD"
    SUB = "SUB"
    JMP = "JMP"
    JZ = "JZ"
    PRINT = "PRINT"
    HALT = "HALT"


@dataclass(frozen=True)
class Instruction:
    opcode: OpCode
    operands: tuple[str, ...] = ()
