# from pathlib import Path

# from vm.vm import VirtualMachine


# def main() -> None:
#     program_path = Path(__file__).parent / "programs" / "sample.q4"
#     vm = VirtualMachine()
#     vm.load_program(program_path)
#     vm.run()


# if __name__ == "__main__":
#     main()


import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from q4_vm.compiler.tokenizer import Tokenizer


def main() -> None:
    tokenizer = Tokenizer()
    program_path = Path(__file__).resolve().parent / "programs" / "hello.btrc"
    tokens = tokenizer.tokenize_file(program_path)
    print(tokens)


if __name__ == "__main__":
    main()