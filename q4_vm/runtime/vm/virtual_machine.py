"""
Q4 Virtual Machine
"""

from runtime.context.execution_context import ExecutionContext
from runtime.execution.executor import InstructionExecutor


class VirtualMachine:

    def __init__(self):

        self.context = ExecutionContext()
        self.executor = InstructionExecutor()

    def load(self, program):

        self.program = program
    def run(self):

            print("\nVirtual Machine Execution")
            print("-" * 60)

            while self.context.registers.pc < len(self.program.instructions):

                instruction = self.program.instructions[
                    self.context.registers.pc
                ]

                self.executor.execute(
                    instruction,
                    self.context
                )

                self.context.registers.pc += 1

            print("\nExecution Finished")

            # ---------------------------------------------------------
            # Final Register State
            # ---------------------------------------------------------
            print("\nFinal Register State")
            print("-" * 60)

            for name, value in self.context.registers.dump().items():
                print(f"{name:8}: {value}")

            # ---------------------------------------------------------
            # Output Buffer
            # ---------------------------------------------------------
            print("\nOutput Buffer")
            print("-" * 60)

            print(self.context.output_buffer)

            # ---------------------------------------------------------
            # Memory Dump (Optional)
            # ---------------------------------------------------------
            print("\nMemory Dump (First 10 Cells)")
            print("-" * 60)

            for index, value in enumerate(self.context.memory.dump(0, 10)):
                print(f"Cell {index}: {value}")