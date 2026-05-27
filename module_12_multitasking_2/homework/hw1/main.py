import time
from multiprocessing.pool import Pool, ThreadPool
from os import cpu_count
import threading

from typing import Dict, List, Any
import sqlite3
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_one_people(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None


def load_peoples_parallel(url):
    """Парсим страницы с людьми в нескольких потоках - параллельно"""

    started_time = time.time()

    urls = [f'{url}{i_num}' for i_num in range(1, 101)]
    with Pool(cpu_count()) as pool:
        response = pool.map(get_one_people, urls)

    logger.info(f"Загрузка данных параллельно заняла {time.time() - started_time} секунд")
    return [people for people in response if people is not None]


def load_peoples_threaded(url):
    """Парсим страницы с людьми в нескольких потоках, но не параллельно, а с помощью concurrency"""

    started_time = time.time()

    urls = [f'{url}{i_num}' for i_num in range(1, 101)]
    with ThreadPool(50) as thread_pool:
        result = thread_pool.map(get_one_people, urls)

    logger.info(f"Загрузка данных многопоточно заняла {time.time() - started_time} секунд")
    return [people for people in result if people is not None]


def parsing_people_data(peoples: List[Dict[Any, Any]]):
    """Берем нужнные данные у каждого человека и сохраняем в виде словаря"""

    peoples_lst: List[Dict] = []
    for people_dict in peoples:
        people_info = {
            'name': people_dict.get('name', None),
            'height': people_dict.get('height', None),
            'gender': people_dict.get('gender', None)
        }
        peoples_lst.append(people_info)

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
    URL = "https://swapi.py4e.com/api/people/"

    for i in range(5):
        print(f"\n--- Прогон {i + 1} ---")
        load_peoples_threaded(url=URL)
        load_peoples_parallel(url=URL)

    # peoples_data: List[Dict[Any, Any]] = parsing_people_data(peoples_dicts)
    # peoples_dicts: List[Dict[Any, Any]] = load_peoples_threaded(url="https://swapi.py4e.com/api/people/")

    # peoples_data: List[Dict[Any, Any]] = parsing_people_data(peoples_dicts)
    # peoples_dicts: List[Dict[Any, Any]] = load_peoples_parallel(url="https://swapi.py4e.com/api/people/")

    # save_people_in_db(peoples_data)


    # Вывод: на данном сервере и данной задаче
    # Pool процессов стабильно выигрывает независимо от нагрузки.
    # Увеличение потоков сверх ~10 только ухудшает результат.

    #20 запросов:
    # Pool(10)      ~1.0 сек  ✓
    # ThreadPool(10) ~1.7 сек

    # 100 запросов:
    #   Pool(10)      ~4.5 сек  ✓
    #   ThreadPool(10) ~5.5 сек
    #   ThreadPool(50) ~7.5 сек  ← хуже всех


