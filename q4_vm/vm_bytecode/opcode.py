"""
BTRC Bytecode Opcodes
"""

from enum import IntEnum


class Opcode(IntEnum):

    START = 0x00
    END = 0x01

    INC = 0x02
    DEC = 0x03

    PRINT = 0x04

    LOOP_START = 0x05
    LOOP_END = 0x06