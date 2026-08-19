from pathlib import Path
import multiprocessing
import time

import requests


URL = "https://cataas.com/cat"
CATS_WE_WANT = 50
OUT_PATH = (Path(__file__).parent / "cats").absolute()

session: requests.Session | None = None


def init_session():
    global session
    session = requests.Session()
    

def get_all_cats() -> None:
    """Получить картинки с котиками параллельно"""

    with multiprocessing.Pool(processes=5, initializer=init_session) as pool:
        pool.map(get_cat, range(1, CATS_WE_WANT + 1))


    # processes = []
    # for i_process in range(1, CATS_WE_WANT + 1):
    #     process = multiprocessing.Process(target=get_cat, args=(i_process,))
    #     process.start()
    #     processes.append(process)
    
    # for process in processes:
    #     process.join()
        
    # for i_p, process in enumerate(processes):
    #     if process.exitcode != 0:
    #          raise RuntimeError(f"процесс {i_p} завершился с ошибкой {process.exitcode}")


def get_cat(idx: int) -> None:
    """Скачивание котиков"""

    if session is None:
        raise RuntimeError("Session не инициализирована")

    response = session.get(URL, timeout=10)
    response.raise_for_status()
    save_image(response.content, idx)

def save_image(content: bytes, idx: int) -> None:
    """Сохранение изображения"""

    file_path = OUT_PATH / f"{idx}.png"
    with open(file_path, mode="wb") as f:
        f.write(content)

def main():
    started_at = time.time()
    OUT_PATH.mkdir(exist_ok=True)
    
    get_all_cats()
    print(f"потраченное время с процессами: {time.time() - started_at}")


if __name__ == "__main__":
    main()
