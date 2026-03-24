import unittest

from my_wtform_flask import app


class TestWTForms(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config["WTF_CSRF_ENABLED"] = False  # ✅ Правильно!

    def setUp(self):
        app.config['TESTING'] = True
        app.config['DEBUG'] = False
        self.app = app.test_client()
        self.base_url = '/registration'

    def test_missing_name_returns_400(self):
        response = self.app.post(self.base_url)  # Пустой POST

        self.assertEqual(400, response.status_code)
        self.assertIn('name', response.data.decode('utf-8'))

    def test_missing_phone_returns_400(self):
        response = self.app.post(self.base_url, data={
            'name': 'Иван',
            'email': 'test@test.com'
        })

        self.assertEqual(400, response.status_code)
        self.assertIn('phone', response.data.decode('utf-8'))

    def test_missing_email_returns_400(self):
        response = self.app.post(self.base_url, data={
            'name': 'Иван',
            'phone': '+79991234567'
        })

        self.assertEqual(400, response.status_code)
        self.assertIn('email', response.data.decode('utf-8'))

    def test_missing_address_returns_400(self):
        response = self.app.post(self.base_url, data={
            'name': 'Иван',
            'phone': '+79991234567',
            'email': 'test@test.com'
        })

        self.assertEqual(400, response.status_code)
        self.assertIn('address', response.data.decode('utf-8'))
