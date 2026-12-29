import asyncio
import time


async def print_power_of_two(name: str, limit: int, frequency: float):
    for i in range(limit):
        print(name, 2 ** i)
        await asyncio.sleep(frequency)
    else:
        print("Done")

async def coroutine_1():
    await print_power_of_two("worker_1", 3, 0.3)

async def coroutine_2():
    await print_power_of_two("worker_2", 3, 0.5)


async def main():
    task_1 = asyncio.create_task(coroutine_1())
    task_2 = asyncio.create_task(coroutine_2())
    await task_1
    await task_2


if __name__ == "__main__":
    start_time = time.time()
    asyncio.run(main())
    print(f"времени заняло: {time.time() - start_time}")
