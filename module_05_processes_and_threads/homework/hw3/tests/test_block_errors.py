import unittest

from block_errors import BlockErrors


class TestBlockErrors(unittest.TestCase):
    def test_context_manager_should_return_error(self):
        """Проверка: менеджер НЕ подавляет чужое исключение"""

        with self.assertRaises(ZeroDivisionError):
            with BlockErrors({TypeError}):
                result = 1 / 0

    def test_context_manager_should_dont_return_error(self):
        """Проверка: менеджер подавляет TypeError"""

        try:
            with BlockErrors({TypeError}):
                result = 1 / '0'
        except:
            self.fail('BlockErrors не подавил TypeError')


    def test_should_not_propagate_expected_error(self):
        """Проверка: менеджер подавляет своё исключение"""

        try:
            with BlockErrors({ZeroDivisionError}):
                result = 1 / 0
        except:
            self.fail("BlockErrors не подавил ZeroDivisionError")


if __name__ == '__main__':
    unittest.main()


