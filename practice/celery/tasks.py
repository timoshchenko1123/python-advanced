import random

from celery import Celery, group, chain
from celery.schedules import crontab


app = Celery(
    'tasks',
    broker='redis://localhost:6379/0',
    backend='redis://localhost:6379'
)


@app.task
def add(x, y):
    return x + y


@app.task
def check_cat():
    if random.random() < 0.5:
       return "Кот ничего не сломал."
    else:
        return "Кот что-то сломал..."
 
@app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    sender.add_periodic_task(60, check_cat.s(),
    name="проверка кота каждые 60 секунд")
    sender.add_periodic_task(
       crontab(hour=7, minute=30, day_of_week=1),
       check_cat.s(),
       name="проверка кота каждый понедельник в 7:30"
   )


@app.task
def buy_milk(volume: int) -> int:
    print(f'Покупаем {volume} литров молока')
    return volume

@app.task
def buy_bread(count: int) -> int:
    print(f'Покупаем {count} буханок хлеба')
    return count

@app.task
def fetch_user_name(_id: int) -> str:
    return f'Пётр {_id}Первый'

@app.task
def greeting_user(name: str) -> str:
    return f'Здравствуй, {name}!'


if __name__ == "__main__":
    result = check_cat.apply_async()
    print(result.get())
    # task1 = buy_milk.s(7)
    # task2 = buy_bread.s(5)

    # task_group = group(task1, task2)
    # result = task_group.apply_async()

    # task_1 = fetch_user_name.s(1)
    # task_2 = greeting_user.s()
    # task_chain = chain(task_1 | task_2)
    # result = task_chain.apply_async()

    # result = result.get()
    # print(result)