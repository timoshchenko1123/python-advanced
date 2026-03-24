"""
Для каждого поля и валидатора в эндпоинте /registration напишите юнит-тест,
который проверит корректность работы валидатора. Таким образом, нужно проверить, что существуют наборы данных,
которые проходят валидацию, и такие, которые валидацию не проходят.
"""

import unittest

from hw1_registration import app


class TestRegistrationForm(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config["WTF_CSRF_ENABLED"] = False

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = True
        self.client = app.test_client()
        self.url = '/registration'

    def test_valid_email_success(self):
        """Правильный email - успех"""
        data = self._get_valid_data(email='test@test.com')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)
        self.assertIn('Вы успешно зарегистрировались', response.data.decode())

    def test_invalid_email_format_fails(self):
        """Неправильный формат email - ошибка"""
        data = self._get_valid_data(email='not-email')
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('email', response.data.decode())

    def test_empty_email_required_fails(self):
        """Пустой email - required ошибка"""
        data = self._get_valid_data(email='')
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('email', response.data.decode())

    def test_phone_10_digits_success(self):
        """Телефон 10 цифр - успех"""
        data = self._get_valid_data(phone='1234567890')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)

    def test_phone_short_fails(self):
        """Телефон <10 цифр - ошибка"""
        data = self._get_valid_data(phone='123')  # 3 цифры
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('phone', response.data.decode())

    def test_phone_long_fails(self):
        """Телефон >10 цифр - ошибка"""
        data = self._get_valid_data(phone='12345678901')  # 11 цифр
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('phone', response.data.decode())

    def test_valid_name_success(self):
        data = self._get_valid_data(name='Иван Иванов')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)

    def test_empty_name_required_fails(self):
        data = self._get_valid_data(name='')
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('name', response.data.decode())

    def test_valid_address_success(self):
        data = self._get_valid_data(address='ул. Ленина 10')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)

    def test_empty_address_required_fails(self):
        data = self._get_valid_data(address='')
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('address', response.data.decode())

    def test_valid_index_success(self):
        """Index число - успех"""
        data = self._get_valid_data(index='123456')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)

    def test_invalid_index_letters_fails(self):
        """Index буквы - ошибка IntegerField"""
        data = self._get_valid_data(index='abc')
        response = self.client.post(self.url, data=data)
        self.assertEqual(400, response.status_code)
        self.assertIn('index', response.data.decode())

    def test_comment_optional_success(self):
        """Comment пустой - успех"""
        data = self._get_valid_data(comment='')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)

    def test_comment_with_text_success(self):
        """Comment заполнен - успех"""
        data = self._get_valid_data(comment='любое сообщение')
        response = self.client.post(self.url, data=data)
        self.assertEqual(200, response.status_code)

    def _get_valid_data(self, **overrides):
        """Вспомогательный метод для базовых данных"""

        base_data = {
            'name': 'Иван',
            'phone': '1234567890',
            'email': 'test@test.com',
            'address': 'ул. Ленина 10',
            'index': '123456',
            'comment': ''
        }
        base_data.update(overrides)
        return base_data

if __name__ == '__main__':
    unittest.main()
