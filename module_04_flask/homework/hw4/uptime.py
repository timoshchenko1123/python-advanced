"""
Напишите GET-эндпоинт /uptime, который в ответ на запрос будет выводить строку вида f"Current uptime is {UPTIME}",
где UPTIME — uptime системы (показатель того, как долго текущая система не перезагружалась).

Сделать это можно с помощью команды uptime.
"""

from flask import Flask
import subprocess

app = Flask(__name__)


@app.route("/uptime", methods=['GET'])
def uptime() -> str:
    try:
        # _uptime = subprocess.check_output(['uptime', '-p'], text=True) - не работает на мак
        # uptime_str = _uptime.strip()
        result = subprocess.check_output(
            "ps -o etime= -p 1", shell=True, text=True
        ).strip()
        return f"Current uptime is {result}", 200
    except Exception as e:
        return f"Error getting uptime: {str(e)}", 500


if __name__ == '__main__':
    app.run(debug=True)
