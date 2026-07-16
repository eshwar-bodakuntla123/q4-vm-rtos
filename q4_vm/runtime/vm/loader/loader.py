"""
Program Loader

Loads compiled bytecode into the Virtual Machine.
"""

from .exceptions import LoaderError


class ProgramLoader:

    def load(self, bytecode):

        if bytecode is None:
            raise LoaderError("No bytecode supplied.")

        if not hasattr(bytecode, "instructions"):
            raise LoaderError("Invalid bytecode object.")

        print("\nProgram Loader")
        print("-" * 60)
        print(f"Loaded {len(bytecode.instructions)} instructions.")

        return bytecode