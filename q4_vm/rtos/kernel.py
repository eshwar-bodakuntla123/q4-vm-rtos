from rtos.scheduler import Scheduler
from rtos.task import Task


class Kernel:
    def __init__(self) -> None:
        self.scheduler = Scheduler()

    def create_task(self, name: str, entrypoint, priority: int = 0) -> Task:
        task = Task(name=name, entrypoint=entrypoint, priority=priority)
        self.scheduler.add_task(task)
        return task

    def start(self) -> None:
        self.scheduler.run()
