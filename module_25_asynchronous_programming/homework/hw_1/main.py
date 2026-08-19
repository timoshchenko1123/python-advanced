import asyncio
from pathlib import Path
import time

import aiohttp


OUT_PATH = (Path(__file__).parent / 'cats').absolute()
URL = "https://cataas.com/cat"
CATS_WE_WANT = 10


def save_image(content: bytes, idx: int):
    """Синхронная функция, сохранение картинки"""

    file_path = OUT_PATH / f"{idx}.png"
    with open(file_path, mode="wb") as f:
        f.write(content)


async def get_cat(client: aiohttp.ClientSession, idx: int):
    async with client.get(URL) as response:
        print(response.status)
        result = await response.read()
        await asyncio.to_thread(save_image, *(result, idx))

async def get_all_cats():
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        corrutines = [get_cat(client, i) for i in range(CATS_WE_WANT)]
        return await asyncio.gather(*corrutines)

def main():
    started_at = time.time()
    OUT_PATH.mkdir(exist_ok=True)
    res = asyncio.run(get_all_cats())
    print(f"потраченное время: {time.time() - started_at}")


if __name__ == "__main__":
    main()


