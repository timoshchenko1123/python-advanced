"""
Консольная утилита lsof (List Open Files) выводит информацию о том, какие файлы используют какие-либо процессы.
Эта команда может рассказать много интересного, так как в Unix-подобных системах всё является файлом.

Но нам пока нужна лишь одна из её возможностей.
Запуск lsof -i :port выдаст список процессов, занимающих введённый порт.
Например, lsof -i :5000.

Как мы с вами выяснили, наш сервер отказывается запускаться, если кто-то занял его порт. Напишите функцию,
которая на вход принимает порт и запускает по нему сервер. Если порт будет занят,
она должна найти процесс по этому порту, завершить его и попытаться запустить сервер ещё раз.
"""
import os
import signal
from typing import List
import subprocess

from flask import Flask


app = Flask(__name__)


def get_pids(port: int) -> List[int]:
    """
    Возвращает список PID процессов, занимающих переданный порт
    @param port: порт
    @return: список PID процессов, занимающих порт
    """

    if not isinstance(port, int):
        raise ValueError

    pids: List[int] = []
    proc_with_port = subprocess.run(f'lsof -i :{port}', stdout=subprocess.PIPE, stderr=subprocess.STDOUT, shell=True, text=True)
    output = proc_with_port.stdout.strip()

    if output:
        for line in output.split('\n')[1:]:
            line_lst = line.strip().split()
            command, pid_str, user = line_lst[0], line_lst[1], line_lst[2]

            # Пропускаем системные процессы
            if user == 'root' or command in ['ControlCe', 'kernel_task']:
                continue

            pids.append(int(pid_str))

    return pids

def free_port(port: int) -> None:
    """
    Завершает процессы, занимающие переданный порт
    @param port: порт
    """

    pids: List[int] = get_pids(port)
    for pid in pids:
        try:
            os.kill(pid, signal.SIGKILL)
            print(f'процесс PID {pid} завершён (SIGTERM)')
        except ProcessLookupError:
            print(f'PID {pid} уже мёртв')
        except PermissionError:
            print(f'PID {pid} — нельзя убить (системный)')

def run(port: int) -> None:
    """
    Запускает flask-приложение по переданному порту.
    Если порт занят каким-либо процессом, завершает его.
    @param port: порт
    """

    free_port(port)
    app.run(port=port)


if __name__ == '__main__':
    run(5000)