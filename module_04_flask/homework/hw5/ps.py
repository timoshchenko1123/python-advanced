"""
Напишите GET-эндпоинт /ps, который принимает на вход аргументы командной строки,
а возвращает результат работы команды ps с этими аргументами.
Входные значения эндпоинт должен принимать в виде списка через аргумент arg.

Например, для исполнения команды ps aux запрос будет следующим:

/ps?arg=a&arg=u&arg=x
"""

from flask import Flask, request
from typing import List
import subprocess, shlex


app = Flask(__name__)

#на мак заработало только с таким запросом - http://127.0.0.1:5000/ps?arg=aux

@app.route("/ps", methods=["GET"])
def ps() -> str:
    args: List[str] = request.args.getlist('arg')
    if not args:
        return '<pre>No arguments provided</pre>', 400

    try:
        safe_args = [shlex.quote(arg) for arg in args]
        cmd = f'ps {' '.join(safe_args)}'
        result = subprocess.check_output(cmd, shell=True, text=True)
        return f'<pre>{result}</pre>', 200

    except subprocess.CalledProcessError as e:
        return f"<pre>Command failed: {e}</pre>", 500
    except Exception as e:
        return f"<pre>Error: {str(e)}</pre>", 500


if __name__ == "__main__":
    app.run(debug=True)
