import json
import unittest
from typing import Dict

from remote_execution import app


class TestRemoteExecution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config['WTF_CSRF_ENABLED'] = False

    def setUp(self):
        app.config["TESTING"] = True
        app.config['DEBUG'] = True
        self.client = app.test_client()
        self.base_url = '/run_code'

    def test_working_time_of_process(self):
        """Проверка: тайм-аут ниже, чем время исполнения."""

        data = self._get_valid_data(timeout=3)
        response = self.client.post(self.base_url, data=json.dumps(data), content_type='application/json')
        json_data = json.loads(response.data)
        self.assertEqual(200, response.status_code)
        self.assertEqual('timeout', json_data['status'])
        self.assertIn('тайм-аут ниже', json_data['message'])

    def test_incorrect_input_in_the_form(self):
        """Проверка: Некорректно введённый timeout в форме"""

        data = self._get_valid_data(timeout=34)
        response = self.client.post(self.base_url, data=json.dumps(data), content_type='application/json')
        json_data = json.loads(response.data)
        self.assertEqual(400, response.status_code)
        self.assertIn('timeout', json_data)
        self.assertIn('Тайм-аут должен быть в диапозоне от 1 до 30 сек', json_data['timeout'][0])

    def test_incorrect_input_in_the_form_2(self):
        """Проверка: Некорректно введённый code в форме"""

        data = self._get_valid_data(code='')
        response = self.client.post(self.base_url, data=json.dumps(data), content_type='application/json')
        json_data = json.loads(response.data)
        self.assertEqual(400, response.status_code)
        self.assertIn('code', json_data)
        self.assertIn('Обязательно укажите какой код будем запускать', json_data['code'][0])

    def test_unsafe_input_in_the_code_field(self):
        """Небезопасный ввод в поле с кодом (проверка на shell=True)."""

        data = self._get_valid_data(code='print()"; echo "hacked')
        response = self.client.post(self.base_url, data=json.dumps(data), content_type='application/json')
        json_data = json.loads(response.data)
        self.assertEqual(200, response.status_code)
        self.assertIn('SyntaxError', json_data.get('stderr', ''))


    def _get_valid_data(self, **overrides) -> Dict:
        """Базовый словарь с параметрами запроса"""

        base_data = {
            'code': 'from time import sleep\nsleep(15)',
            'timeout': 3,
        }
        base_data.update(overrides)

        return base_data


if __name__ == '__main__':
    unittest.main()
