from dataclasses import dataclass, field
from enum import Enum
from typing import Callable


class TaskState(str, Enum):
    READY = "READY"
    RUNNING = "RUNNING"
    DONE = "DONE"


@dataclass
class Task:
    name: str
    entrypoint: Callable[[], None]
    priority: int = 0
    state: TaskState = field(default=TaskState.READY, init=False)

    def run(self) -> None:
        self.state = TaskState.RUNNING
        self.entrypoint()
        self.state = TaskState.DONE
