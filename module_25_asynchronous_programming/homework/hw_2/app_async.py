import asyncio
import time
from pathlib import Path

import aiofiles
import aiohttp

OUT_PATH = (Path(__file__).parent / 'cats').absolute()
URL = "https://cataas.com/cat"
CATS_WE_WANT = 50


async def get_cat(client: aiohttp.ClientSession, idx: int):
    async with client.get(URL) as response:
        if response.status == 200:
            result = await response.read()
            await save_image(result, idx)
        else:
            raise RuntimeError(f"Ошибка загрузки котика: {response.status}")

async def save_image(content: bytes, id: int):
    file_path = OUT_PATH / f"{id}.png"
    async with aiofiles.open(file_path, mode="wb") as f:
        await f.write(content)

async def get_all_cats():
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        corroutines = [get_cat(client, i) for i in range(CATS_WE_WANT)]
        return await asyncio.gather(*corroutines)

def main():
    started_at = time.time()
    print(type(OUT_PATH))
    OUT_PATH.mkdir(exist_ok=True)
    res = asyncio.run(get_all_cats())
    print(f"потраченное время с асинхронкой: {time.time() - started_at}")


if __name__ == "__main__":
    main()



# event loop
#  ├── Task: get_all_cats          ← уже стоит на await gather(...)
#  ├── Task: get_cat(..., 0)       ← дошёл до await client.get(...)
#  ├── Task: get_cat(..., 1)
#  └── Task: get_cat(..., 2)

# Главный урок
# Event loop крутит Task. await паркует текущую Task и отдаёт loop право выбрать другую. 
# async with нужен, когда захват/освобождение ресурса сами ждут I/O. 
# ClientSession — это пул HTTP-соединений, не транзакция.

