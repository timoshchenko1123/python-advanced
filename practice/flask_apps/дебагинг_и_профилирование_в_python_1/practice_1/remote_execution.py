"""
Напишите эндпоинт, который принимает на вход код на Python (строка)
и тайм-аут в секундах (положительное число не больше 30).
Пользователю возвращается результат работы программы, а если время, отведённое на выполнение кода, истекло,
то процесс завершается, после чего отправляется сообщение о том, что исполнение кода не уложилось в данное время.
"""

import resource
import shlex
import subprocess

from flask import Flask, request, jsonify
from flask_wtf import FlaskForm
from werkzeug.exceptions import InternalServerError
from wtforms import StringField, IntegerField
from wtforms.validators import InputRequired, NumberRange, Optional

app = Flask(__name__)


class CodeForm(FlaskForm):
    code = StringField(validators=[InputRequired(message='Обязательно укажите какой код будем запускать')])
    timeout = IntegerField(validators=[InputRequired(), NumberRange(min=1, max=30, message='Тайм-аут должен быть в диапозоне от 1 до 30 сек')])


def set_limit():
    """Альтернатива prlimit - которая есть на mac. Обеспечивает выполнение только одного процесса"""
    #принцип я понял, не даем 'размножаться' процессу (он не сможет создать дочерние процессы), тем самым будет выполнен только один процесс

    resource.setrlimit(resource.RLIMIT_NPROC, (1, 1))  # макс. 1 процесс

def run_python_code_in_subprocess(code: str, timeout: int):
    cmd = shlex.split('python3 -c') #prlimit --nproc=1:1 нет на мак
    cmd.append(code)
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, preexec_fn=set_limit)

    try:
        stdout, stderr = process.communicate(timeout=timeout)
        result = {
            'status': 'success',
            'stdout': stdout,
            'stderr': stderr,
            'message': 'код уложился, в тайм-аут'
        }
    except subprocess.TimeoutExpired:
        process.kill()
        stdout, stderr = process.communicate()
        result = {
            'status': 'timeout',
            'stdout': stdout,
            'stderr': stderr,
            'message': 'тайм-аут ниже, чем время исполнения'
        }

    return result


@app.route('/run_code', methods=['POST'])
def run_code():
    if request.is_json:
        form = CodeForm(data=request.json)
    else:
        form = CodeForm(data=request.form)

    if form.validate_on_submit():
        result = run_python_code_in_subprocess(form.code.data, form.timeout.data)
        return jsonify(result), 200
    else:
        return form.errors, 400


@app.route('/testing', methods=['GET'])
def testing():
    num_1 = request.args.get('num_1', type=float)
    num_2 = request.args.get('num_2', type=float)
    result = num_1 / num_2
    return str(result), 200




@app.errorhandler(InternalServerError)
def exception_handler(e: InternalServerError):
    original: Optional[Exception] = getattr(e, 'original_exception', None)

    if original is not None:
        if isinstance(original, ZeroDivisionError):
            # with open('errors.log', 'a') as f:
            #     f.write(f'original filename: {original.filename}; Exception info: {original.strerror}')
            return 'на ноль делить нельзя', 400
        elif isinstance(original, FileNotFoundError):
            with open('errors.log', 'a') as f:
                f.write(f'original filename: {original.filename}; Exception info: {original.strerror}')
            return 'ошибка файла', 400
    else:
        return str(e), 400


if __name__ == '__main__':
    app.config["WTF_CSRF_ENABLED"] = False
    print(app.url_map.)
    app.run()
# @app.errorhandler(ZeroDivisionError)
# def zero_division_error_handler(e: ZeroDivisionError):
#     return 'На ноль делить нельзя !!!', 400
