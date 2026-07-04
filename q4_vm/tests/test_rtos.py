from rtos.kernel import Kernel


def test_kernel_runs_tasks_by_priority() -> None:
    calls = []
    kernel = Kernel()

    kernel.create_task("second", lambda: calls.append("second"), priority=2)
    kernel.create_task("first", lambda: calls.append("first"), priority=1)
    kernel.start()

    assert calls == ["first", "second"]
