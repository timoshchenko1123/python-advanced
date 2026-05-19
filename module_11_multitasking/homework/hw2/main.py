import time
import threading
import math

from typing import Dict, List, Any
import sqlite3
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_peoples(url: str, results: List = None, lock = None):
    response = requests.get(url)
    if results is not None and lock is not None:
        with lock:
            results.extend(response.json()['results'])
            return None

    return response.json()

def load_peoples_sync(quantity: int, url: str) -> List[Dict[Any, Any]]:
    """Парсим страницы с людьми в одном (основном) потоке - синхронно"""

    started_time = time.time()

    next_url: str = url
    peoples_lst: List[Dict] = []


    while next_url and len(peoples_lst) < quantity:
        people_data_dict = get_peoples(next_url) #парсим новую страницу

        for people in people_data_dict["results"][:quantity]:
            people_info = {
                'name': people.get('name', None),
                'height': people.get('height', None),
                'gender': people.get('gender', None)
            }
            peoples_lst.append(people_info)

        next_url = people_data_dict["next"]

    logger.info(f"Загружено {quantity} людей за {time.time() - started_time} секунд (Синхронно)")

    return peoples_lst

def load_peoples_parallel(quantity: int, url: str):
    """Парсим страницы с людьми в нескольких потоках - параллельно"""

    started_time = time.time()

    page_size = 10
    pages_needed = math.ceil(quantity / page_size)

    results = []
    threads = []

    lock = threading.Lock()
    for i_page in range(1, pages_needed + 1):
        need_page = f"{url}?page={i_page}"
        thread = threading.Thread(target=get_peoples, args=(need_page, results, lock))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

    peoples_lst: List[Dict] = []
    for people_dict in results:
        people_info = {
            'name': people_dict.get('name', None),
            'height': people_dict.get('height', None),
            'gender': people_dict.get('gender', None)
        }
        peoples_lst.append(people_info)

    peoples_lst = peoples_lst[:quantity]
    logger.info(f"Загружено {quantity} людей за {time.time() - started_time} секунд (параллельно)")

    return peoples_lst

def save_people_in_db(peoples_lst: List[Dict[Any, Any]]):
    with sqlite3.connect('peoples_sw_db.db') as conn:
        cursor = conn.cursor()

        cursor.execute("""
        create table if not exists peoples_sw (
            id integer primary key autoincrement,
            name text not null,
            height integer not null,
            gender text not null
            )""")

        for people in peoples_lst:

            name = people.get("name")
            height = people.get("height")
            gender = people.get("gender")

            cursor.execute("""
            insert into peoples_sw (name, height, gender)
            values (?, ?, ?)""", (name, height, gender))

        conn.commit()

if __name__ == "__main__":
    peoples_1 = load_peoples_sync(quantity=20, url="https://swapi.py4e.com/api/people/")
    peoples_2 = load_peoples_parallel(quantity=20, url="https://swapi.py4e.com/api/people/")
    save_people_in_db(peoples_2)