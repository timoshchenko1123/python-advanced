from typing import Dict

from flask_apps import Flask
from datetime import datetime


app = Flask(__name__)
STORAGE: Dict[int, Dict[int, int]] = {}


@app.route('/add/<date>/<int:amount>')
def add(date, amount):
    """Cохранение информации о совершённой в рублях трате за какой-то день;"""

    try:
        date = datetime.strptime(date, '%Y%m%d')
    except Exception:
        return ('Вы ввели дату в неправильном формате. <br>'
                'Нужно YYYYMMDD, где YYYY — год, MM — месяц (от 1 до 12), DD — число (от 01 до 31)')

    year = date.year
    month = date.month

    STORAGE.setdefault(year, {}).setdefault(month, 0)
    STORAGE[year][month] += amount

    return f"Добавлено {amount} руб. за {year}/{month}"


@app.route('/calculate/<int:year>')
def calculate_year(year):
    """получение суммарных трат за указанный год"""

    total = sum(month_total for month_total in STORAGE.get(year, {}).values())
    return f"Траты за {year}: {total} руб."


@app.route('/calculate/<int:year>/<int:month>')
def calculate_month(year, month):
    """получение суммарных трат за указанный месяц"""

    total = STORAGE.get(year, {}).get(month, 0)
    return f"Траты за {year}/{month}: {total} руб."






if __name__ == '__main__':
    app.run(debug=True)