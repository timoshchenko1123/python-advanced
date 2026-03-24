from datetime import datetime, date
import re
from flask_apps import Flask, request

app = Flask(__name__)


@app.route('/search', methods=['GET'])
def search():
    cell_tower_ids = request.args.getlist('cell_tower_id', type=int)
    if not cell_tower_ids or any(id_ <= 0 for id_ in cell_tower_ids):
        return 'cell_tower_id должен быть >0', 400

    date_from_str = request.args.get('date_from')  # Одиночный!
    date_to_str = request.args.get('date_to')
    if date_from_str:
        try:
            date_from = datetime.strptime(date_from_str, '%Y%m%d').date()
            if date_from > date.today():
                return 'date_from не в будущем', 400
        except ValueError:
            return 'date_from: неверный формат YYYYMMDD', 400
    else:
        date_from = None

    if date_to_str:
        try:
            date_to = datetime.strptime(date_to_str, '%Y%m%d').date()
            if date_to > date.today():
                return 'date_to не в будущем', 400
        except ValueError:
            return 'date_to: неверный формат YYYYMMDD', 400
    else:
        date_to = None

    if date_from and date_to and date_from >= date_to:
        return 'date_to > date_from', 400

    phone_prefixes = request.args.getlist('phone_prefix')
    for prefix in phone_prefixes:
        if not re.match(r'^\d{1,10}\*$', prefix):  # 1-10 цифр + '*'
            return f'phone_prefix неверный: {prefix}', 400

    protocols = request.args.getlist('protocol')
    valid_protocols = {'2G', '3G', '4G'}
    if any(p not in valid_protocols for p in protocols):
        return 'protocol: только 2G/3G/4G', 400

    signal_level = request.args.get('signal_level', type=float)

    return (f'search for {cell_tower_ids} cell towers, criteria:<br>'
            f'phone_prefixes: {phone_prefixes}<br>'
            f'protocols: {protocols}<br>'
            f'signal_level: {signal_level}<br>'
            f'dates: {date_from} - {date_to}')


@app.route('/search_2', methods=['GET'])
def search_2():
    print("DEBUG:", dict(request.args))  # Смотри в Flask консоль!

    return f"""
    Получено:<br>
    cell_tower_id: {request.args.getlist('cell_tower_id')}<br>
    phone_prefix: {request.args.getlist('phone_prefix')}<br>
    protocol: {request.args.getlist('protocol')}<br>
    signal_level: {request.args.get('signal_level')}<br>
    date_from: {request.args.get('date_from')}
    """



@app.route('/sum-product', methods=['GET'])
def sum_product():
    nums = request.args.getlist('nums', type=int)
    if not nums:
        return 'nums обязателен', 400
    total_sum = sum(nums)
    product = 1
    for n in nums:
        product *= n
    return f'Сумма: {total_sum}, Произведение: {product}'

@app.route('/pairs', methods=['GET'])
def pairs():
    a = request.args.getlist('A', type=int)
    b = request.args.getlist('B', type=int)
    if not a or not b:
        return 'A и B обязательны', 400
    pairs = [(x, y) for x in a for y in b]
    return f'Пары: {pairs}'

@app.route('/closest', methods=['GET'])
def closest():
    a = request.args.getlist('A', type=int)
    x = request.args.get('X', type=int)
    if not a or x is None:
        return 'A и X обязательны', 400
    # Предполагаем A отсортирован
    closest_val = min(a, key=lambda val: abs(val - x))
    return f'Ближайшее к {x}: {closest_val}'


if __name__ == '__main__':
    app.run(debug=True)