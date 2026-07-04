from pathlib import Path

from vm.vm import VirtualMachine


def main() -> None:
    program_path = Path(__file__).parent / "programs" / "sample.q4"
    vm = VirtualMachine()
    vm.load_program(program_path)
    vm.run()


if __name__ == "__main__":
    main()
