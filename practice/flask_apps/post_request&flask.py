from flask_apps import Flask, request


app = Flask(__name__)

def bubble_sort(lst):

    lst_len = len(lst)
    for i in range(lst_len):
        for index in range(0, lst_len - i - 1):
            if lst[index + 1] < lst[index]:
                lst[index], lst[index + 1] = lst[index + 1], lst[index]

    return lst

@app.route('/sum_1', methods=['POST'])
def sum_1():
    nums_1 = request.form.getlist('nums_1', type=int)
    nums_2 = request.form.getlist('nums_2', type=int)

    result = ', '.join(str(a + b) for (a, b) in zip(nums_1, nums_2))

    return f'сумма чисел: {result}'


@app.route('/sum_2', methods=['POST'])
def sum_2():
    nums_1_str = request.form.get('nums_1', '')
    nums_2_str = request.form.get('nums_2', '')

    nums_1 = [int(num.strip()) for num in nums_1_str.split(',')]
    nums_2 = [int(num.strip()) for num in nums_2_str.split(',')]

    result = ', '.join(str(a + b) for a, b in zip(nums_1, nums_2))

    return result, 200


@app.route('/sum_3', methods=['POST'])
def sum_3():
    request_data = request.get_json()

    if not request_data:
        return 'JSON обязателен!', 400

    nums_1 = request_data.get('nums_1')
    nums_2 = request_data.get('nums_2')

    result = ', '.join(str(a + b) for a, b in zip(nums_1, nums_2))

    return result, 200


@app.route('/prices', methods=['POST'])
def prices():
    data_str = request.form.get('prices', '')

    if not data_str:
        return 'отствуют цены', 200

    data_lst = [int(num.strip()) for num in data_str.split(',')]
    data_lst = bubble_sort(data_lst)
    result = ', '.join(str(num) for num in data_lst)

    return f'отсортированные цены {result}', 200


if __name__ == '__main__':
    app.run(debug=True)




