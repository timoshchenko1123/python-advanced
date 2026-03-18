import unittest

from accounting import app, STORAGE


class TestAccounting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Заполняем STORAGE начальными данными для всех тестов"""

        STORAGE.clear()
        STORAGE[2024] = {3: 1000, 4: 2000}

    def setUp(self):
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        self.app = app.test_client()

    def test_add_valid_date(self):
        """Добавление валидной даты"""

        response = self.app.get('/add/20240317/500')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Добавлено 500 руб', response.data.decode())


    def test_add_valid_date_different_month(self):
        """Добавление в другой месяц"""

        response = self.app.get('/add/20240515/300')
        self.assertEqual(response.status_code, 200)
        self.assertIn('2024/5', response.data.decode())

    def test_add_invalid_date_format(self):
        """Неверный формат даты — НЕ YYYYMMDD"""

        response = self.app.get('/add/2024-03-17/100')
        self.assertEqual(response.status_code, 200)
        self.assertIn('неправильном формате', response.data.decode())

    def test_add_invalid_month(self):
        """Невалидный месяц (13)"""

        response = self.app.get('/add/20241301/100')
        self.assertEqual(response.status_code, 200)
        self.assertIn('неправильном формате', response.data.decode())

    def test_calculate_year_with_data(self):
        """Сумма за год с данными"""

        response = self.app.get('/calculate/2024')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Траты за 2024:', response.data.decode())

    def test_calculate_year_empty(self):
        """Сумма за год без данных"""

        response = self.app.get('/calculate/2023')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Траты за 2023: 0 руб', response.data.decode())

    def test_calculate_month_with_data(self):
        """Сумма за месяц с данными"""

        response = self.app.get('/calculate/2024/3')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Траты за 2024/3:', response.data.decode())

    def test_calculate_month_empty(self):
        """Сумма за месяц без данных"""

        response = self.app.get('/calculate/2024/6')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Траты за 2024/6: 0 руб', response.data.decode())

    def test_calculate_nonexistent_year(self):
        """Год вообще отсутствует в STORAGE"""

        response = self.app.get('/calculate/2025')
        self.assertEqual(response.status_code, 200)
        self.assertIn('Траты за 2025: 0 руб', response.data.decode())
