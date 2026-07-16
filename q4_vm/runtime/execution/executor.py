"""
Instruction Executor

Executes one bytecode instruction.
"""

from vm_bytecode.opcode import Opcode
from runtime.execution.exceptions import UnknownOpcodeError


class InstructionExecutor:

    def execute(self, instruction, context):

        opcode = instruction.opcode

        if opcode == Opcode.START:
            self._start(context)

        elif opcode == Opcode.END:
            self._end(context)

        elif opcode == Opcode.INC:
            self._inc(context)

        elif opcode == Opcode.DEC:
            self._dec(context)

        elif opcode == Opcode.PRINT:
            self._print(context)

        elif opcode == Opcode.LOOP_START:
            self._loop_start(context)

        elif opcode == Opcode.LOOP_END:
            self._loop_end(context)

        else:
            raise UnknownOpcodeError(f"Unknown opcode: {opcode}")

    def _start(self, context):
        print("[EXEC] START")

    def _end(self, context):
        print("[EXEC] END")

    def _inc(self, context):
        context.registers.dp += 1
        print(f"[EXEC] INC -> DP={context.registers.dp}")

    def _dec(self, context):
        context.registers.dp -= 1
        print(f"[EXEC] DEC -> DP={context.registers.dp}")

    def _print(self, context):
        value = context.memory.read(context.registers.dp)
        context.output_buffer.append(value)
        print(f"[EXEC] PRINT -> {value}")

    def _loop_start(self, context):
        print("[EXEC] LOOP_START")

    def _loop_end(self, context):
        print("[EXEC] LOOP_END")