# import sys
#
#
# def decrypt(encryption: str) -> str:
#     result: list = []
#     dots: int = 0
#     for symbol in encryption:
#         if symbol != '.':
#             result.append(symbol)
#             dots = 0
#             continue
#
#         dots += 1
#         if dots == 2 and result:
#             result.pop()
#             dots = 0
#
#     return ''.join(result)
#
#
# if __name__ == '__main__':
#     data: str = sys.stdin.read()
#     decryption: str = decrypt(data)
#     print(decryption)


from flask_apps import Flask


app = Flask(__name__)

@app.route('/decrypting/<path:string>')
def decrypting(string):

    result = decrypt(string)
    return result


def decrypt(string: str) -> str:
    stack = []
    i = 0

    while i < len(string):
        char = string[i]

        # Если буква/пробел/цифра — добавляем в стек
        if char != '.':
            stack.append(char)
            i += 1
            continue

        # Проверяем две точки ".."
        if i + 1 < len(string) and string[i:i + 2] == '..':
            if stack:  # Удаляем последний символ
                stack.pop()
            i += 2  # Пропускаем ".."
            continue

        # Одна точка после буквы — оставляем букву (ничего не делаем)
        # Просто пропускаем точку
        i += 1

    return ''.join(stack)


if __name__ == '__main__':
    app.run(debug=True)