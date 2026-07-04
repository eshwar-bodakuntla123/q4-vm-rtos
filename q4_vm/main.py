"""
Q4 Virtual Machine & RTOS Prototype

Main Entry Point

Pipeline:
Source File
    ↓
Tokenizer
    ↓
Validator
    ↓
Parser
    ↓
AST
    ↓
Compiler
    ↓
Intermediate Representation (IR)
"""

import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from compiler.tokenizer import Tokenizer
from compiler.validator import Validator, ValidationError
from compiler.parser import Parser
from compiler.compiler import Compiler
from vm_bytecode.generator import BytecodeGenerator
from runtime.memory.memory import Memory
from runtime.cpu.registers import Registers
from runtime.context.execution_context import ExecutionContext



def print_header():
    print("=" * 60)
    print("        Q4 Virtual Machine & RTOS Prototype")
    print("=" * 60)
    print()


def main():

    print_header()

    program_path = Path("q4_vm/programs/hello.btrc")

    if not program_path.exists():
        print(f"Program not found: {program_path}")
        return

    source = program_path.read_text(encoding="utf-8")

    print("Source Program")
    print("-" * 60)
    print(source)

    tokenizer = Tokenizer()
    validator = Validator()
    parser = Parser()
    compiler = Compiler()
    generator = BytecodeGenerator()
    memory = Memory()
    registers = Registers()
    context = ExecutionContext()

    try:

        # -----------------------------------------------------
        # Tokenizer
        # -----------------------------------------------------
        tokens = tokenizer.tokenize(source)

        print("\nTokens")
        print("-" * 60)
        print(tokens)

        # -----------------------------------------------------
        # Validator
        # -----------------------------------------------------
        validator.validate(tokens)

        print("\nValidation")
        print("-" * 60)
        print("SUCCESS")

        # -----------------------------------------------------
        # Parser
        # -----------------------------------------------------
        program = parser.parse(tokens)

        print("\nAbstract Syntax Tree (AST)")
        print("-" * 60)

        for node in program.instructions:
            print(node.instruction)

        # -----------------------------------------------------
        # Compiler
        # -----------------------------------------------------
        ir_program = compiler.compile(program)

        print("\nIntermediate Representation (IR)")
        print("-" * 60)

        for instruction in ir_program.instructions:
            print(instruction)

        # -----------------------------------------------------
        # Bytecode Generator
        # -----------------------------------------------------
        print("\nBytecode Generation")
        print("-" * 60)
        bytecode = generator.generate(ir_program)

        for index, instruction in enumerate(bytecode.instructions):
            print(f"{index}   0x{instruction.opcode.value:02X}    {instruction.opcode.name}")

        # -----------------------------------------------------
        # Memory Dump
        # -----------------------------------------------------
        print("\nMemory Dump (First 10 Cells)")
        print("-" * 60)
        # memory.reset()
        # memory.write(0, 123)
        for index, value in enumerate(memory.dump(0, 10)):
            print(f"Cell {index}: {value}")

        # -----------------------------------------------------
        # Register Dump
        # -----------------------------------------------------
        print("\nRegister Dump")
        print("-" * 60)
        # registers.reset()
        # registers.pc = 5
        # registers.dp = 10
        # registers.acc = 42
        # registers.flags = 0b00001111
        for name, value in registers.dump().items():
            print(f"{name:8}: {value}")

        #-----------------------------------------------------
        # Execution Context Dump
        #-----------------------------------------------------
        print("\nExecution Context Dump")
        print("-" * 60)
        # context.reset()
        print("Memory Size:", context.memory.size)
        print("Registers:", context.registers.dump())
        print("Output Buffer:", context.output_buffer)
        

        print("\nCompilation completed successfully.")

    except ValidationError as e:
        print(f"\nValidation Error: {e}")

    except Exception as e:
        print(f"\nUnexpected Error: {e}")


if __name__ == "__main__":
    main()