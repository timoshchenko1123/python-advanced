from typing import Generator, Iterator, Optional


def get_avg() -> Generator[Optional[float], int, None]:
    total = 0
    count = 0
    average = None

    while True:
        value = yield average
        total += value
        count += 1
        average = total / count
        



gen = get_avg()
next(gen)
print(gen.send(10))
print(gen.send(20))
print(gen.send(30))

