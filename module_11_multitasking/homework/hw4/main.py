import threading
from queue import PriorityQueue
import random
import time
from typing import Callable
import logging


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Task:
    def __init__(self, priority: int, func: Callable, args = ()):
        self.priority = priority
        self.func = func
        self.args = args

    def run(self):
        self.func(*self.args)

    def __repr__(self):
        args_str = ", ".join(str(a) for a in self.args)
        return f"Task(priority={self.priority}).\t{self.func.__name__}({args_str})"

    def __lt__(self, other):
        return self.priority < other.priority


class Producer(threading.Thread):
    def __init__(self, queue: PriorityQueue, event_flag: threading.Event):
        super().__init__()
        self.queue = queue
        self.event_flag = event_flag

    def run(self):
        logger.info('Producer running')
        for _ in range(10):
            priority = random.randint(0,10)
            func = time.sleep
            time_to_sleep = random.uniform(0.1, 1.0)
            task = Task(priority, func, (time_to_sleep,))

            self.queue.put((priority, task))

        logger.info('The producer has completed his work')
        self.event_flag.set()


class Consumer(threading.Thread):
    def __init__(self, queue: PriorityQueue, event_flag: threading.Event):
        super().__init__()
        self.queue = queue
        self.event_flag = event_flag

    def run(self):
        self.event_flag.wait()

        logger.info('Consumer running')
        while not self.queue.empty():
            priority, task = self.queue.get()
            logger.info(f'>running {task}')
            task.run()
            self.queue.task_done()
        logger.info('The consumer has completed his work')


if __name__ == "__main__":
    event = threading.Event()
    task_queue = PriorityQueue()
    producer = Producer(task_queue, event)
    consumer = Consumer(task_queue, event)

    producer.start()
    consumer.start()

    producer.join()
    consumer.join()
