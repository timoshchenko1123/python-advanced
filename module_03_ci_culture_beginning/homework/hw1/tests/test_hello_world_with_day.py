import unittest
from datetime import datetime

from freezegun import freeze_time

from hello_world_with_name import app


class HelloWorldWithName(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/'

    def test_can_get_correct_username_in_url(self):
        username = 'pasha'
        response = self.app.get(self.base_url + username)
        response_text = response.data.decode()
        self.assertTrue(username in response_text)

    def test_can_get_correct_username_with_weekdate(self):
        username = 'хорошей среды'
        response = self.app.get(self.base_url + username)
        self.assertEqual(response.status_code, 200)

    def test_can_get_correct_weekdate_returned(self):
        username = 'pasha'

        weekdays = ('Хорошего понедельника', 'Хорошего вторника', 'Хорошей среды', 'Хорошего четверга',
                    'Хорошей пятницы', 'Хорошей субботы', 'Хорошего воскресенья')

        for week_num in range(7):
            test_date = datetime(2023, 10, 2 + week_num)

            with freeze_time(test_date):
                response = self.app.get(self.base_url + username)
                self.assertIn(weekdays[week_num], response.data.decode())


class HelloWorldNegativeTest(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/hello-world/'

    def test_empty_name(self):
        """Пустое имя"""

        response = self.app.get(self.base_url)
        self.assertEqual(response.status_code, 404)

    def test_name_with_spaces(self):
        """Имя с пробелами"""

        response = self.app.get(self.base_url + 'паша иван')
        self.assertEqual(response.status_code, 200)
        self.assertIn('паша иван', response.data.decode())

    def test_very_long_name(self):
        """Очень длинное имя (1000 символов)"""

        long_name = 'a' * 1000
        response = self.app.get(self.base_url + long_name)
        self.assertEqual(response.status_code, 200)
        self.assertIn(long_name[:10], response.data.decode())