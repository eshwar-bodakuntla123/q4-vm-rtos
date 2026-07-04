from collections import deque

from rtos.task import Task, TaskState


class Scheduler:
    def __init__(self) -> None:
        self._queue: deque[Task] = deque()

    def add_task(self, task: Task) -> None:
        self._queue.append(task)
        self._queue = deque(sorted(self._queue, key=lambda item: item.priority))

    def run(self) -> None:
        while self._queue:
            task = self._queue.popleft()
            if task.state == TaskState.READY:
                task.run()
