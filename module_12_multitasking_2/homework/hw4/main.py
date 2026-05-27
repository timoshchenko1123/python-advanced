import requests
import time
from queue import PriorityQueue, Empty
import threading


def get_date_from_server(timestamp: float):
    response = requests.get(f'http://127.0.0.1:8080/timestamp/{timestamp}')
    if response.status_code == 200:
        return response.text
    return None


def worker(queue: PriorityQueue):
    """Поток - работник, который получает дату от сервера и кладет ее в очерерь queue"""

    end_time = time.time() + 20

    while time.time() < end_time:
        timestamp = time.time()
        date = get_date_from_server(timestamp)
        queue.put((timestamp, f"{timestamp} {date}"))
        time.sleep(1)


def writer(queue: PriorityQueue, workers_done):
    """Поток - писатель, записывает логи в файл"""

    while not workers_done.is_set() or not queue.empty():
        try:
            ts, log_line = queue.get(timeout=1)
            with open('server_logs.txt', 'a') as f:
                f.write(log_line + '\n')
            queue.task_done()
        except Empty:
            continue



if __name__ == '__main__':
    queue = PriorityQueue()
    workers_done = threading.Event()

    writer_thread = threading.Thread(target=writer, args=(queue, workers_done,))
    writer_thread.start()

    threads = []
    for _ in range(10):
        t = threading.Thread(target=worker, args=(queue,))
        t.start()
        threads.append(t)
        time.sleep(1)

    for t in threads:
        t.join()

    workers_done.set()
    writer_thread.join()