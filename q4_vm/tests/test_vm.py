from pathlib import Path

from q4_vm.runtime.vm.vm import VirtualMachine


def test_sample_program_outputs_sum() -> None:
    vm = VirtualMachine()
    sample = Path(__file__).parents[1] / "programs" / "sample.q4"

    output = vm.load_program(sample) or vm.run()

    assert output == [10]
    assert vm.cpu.registers.read("R0") == 10


def test_conditional_jump() -> None:
    vm = VirtualMachine()
    vm.program = [
        vm.decoder.decode("LOAD R0, 0"),
        vm.decoder.decode("JZ R0, 3"),
        vm.decoder.decode("LOAD R1, 99"),
        vm.decoder.decode("LOAD R1, 7"),
        vm.decoder.decode("HALT"),
    ]

    vm.run()

    assert vm.cpu.registers.read("R1") == 7
