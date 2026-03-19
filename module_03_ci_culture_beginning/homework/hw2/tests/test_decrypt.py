import unittest

from decrypt import app


class TestDecrypt(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["DEBUG"] = False
        self.app = app.test_client()
        self.base_url = '/decrypting'

    def test_single_operations(self):
        """Одна точка: абра-кадабра. в абра-кадабра"""

        with self.subTest("абра-кадабра."):
            response = self.app.get(self.base_url + "/абра-кадабра.")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.data.decode(), "абра-кадабра")

    def test_double_do_delete(self):
        """Две точки .. удаляют предыдущий символ"""

        cases = [
            ("абраа..-кадабра", "абра-кадабра"),
            ("абра--..кадабра", "абра-кадабра")
        ]

        for user_string, expected_result in cases:
            with self.subTest(user_string=user_string): #subTest показывает где сломался код
                response = self.app.get(self.base_url + "/" + user_string)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.data.decode(), expected_result)

    def test_mixed_patterns(self):
        """Смесь .. и ."""

        cases = [
            ("абраа..-.кадабра", "абра-кадабра"),
            ("абрау...-кадабра", "абра-кадабра")
        ]

        for user_string, expected_result in cases:
            with self.subTest(user_string=user_string):
                response = self.app.get(self.base_url + "/" + user_string)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.data.decode(), expected_result)

    def test_many_dots_delete(self):
        """Много точек удаляют всё"""

        cases = [
            ("абра........", ""),
            ("абр......a.", "a"),
            ("1.......................", "")
        ]

        for user_string, expected_result in cases:
            with self.subTest(user_string=user_string):
                response = self.app.get(self.base_url + "/" + user_string)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.data.decode(), expected_result)

    def test_empty_cases(self):
        """Пустой результат"""

        with self.subTest("."):
            response = self.app.get(self.base_url + "/.")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.data.decode(), "")
