from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import threading
import time

import requests



URL = "https://cataas.com/cat"
CATS_WE_WANT = 50
OUT_PATH = (Path(__file__).parent / "cats").absolute()

sessions = []
sessions_lock = threading.Lock()
thread_local = threading.local()


def get_all_cats() -> None:
    """Получить картинки с котиками многопоточно"""

    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [
            executor.submit(get_cat, idx)
            for idx in range(1, CATS_WE_WANT + 1)
        ]

        try:
            for future in as_completed(futures):
                future.result()
        finally:
            close_sessions()


def get_session() -> requests.Session:
    if not hasattr(thread_local, "session"):
        thread_local.session = requests.Session()
        
        with sessions_lock:
            sessions.append(thread_local.session)

    return thread_local.session


def close_sessions() -> None:
    with sessions_lock:
        for session in sessions:
            session.close()

        sessions.clear()


def get_cat(idx: int) -> None:
    """Скачивание котиков"""
    
    session: requests.Session = get_session()

    with session.get(URL, timeout=10) as response:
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
    print(f"потраченное время c потоками: {time.time() - started_at}")


if __name__ == "__main__":
    main()



"""другие варианты get_all_cats()"""

# with requests.Session() as session:
    #     with ThreadPoolExecutor(max_workers=10) as executor:
    #         futures = [
    #             executor.submit(get_cat, session, idx) 
    #             for idx in range(1, CATS_WE_WANT + 1)
    #         ]

    #         for future in as_completed(futures):
    #             future.result()


        # threads = []
        # for i_thread in range(1, CATS_WE_WANT + 1):
        #     thread = threading.Thread(target=get_cat, args=(i_thread,))
        #     thread.start()
        #     threads.append(thread)
        
        # for thread in threads:
        #     thread.join()