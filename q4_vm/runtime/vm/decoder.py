from q4_vm.runtime.cpu.instruction import Instruction, OpCode


class Decoder:
    def decode(self, line: str) -> Instruction:
        normalized = line.replace(",", " ")
        parts = normalized.split()
        if not parts:
            raise ValueError("Cannot decode an empty instruction")

        opcode = self._decode_opcode(parts[0])
        return Instruction(opcode=opcode, operands=tuple(parts[1:]))

    def _decode_opcode(self, token: str) -> OpCode:
        try:
            return OpCode(token.upper())
        except ValueError as exc:
            raise ValueError(f"Unknown opcode: {token}") from exc
