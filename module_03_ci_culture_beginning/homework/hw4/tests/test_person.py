from datetime import datetime

import unittest
from unittest.mock import patch

from person import Person


class TestPerson(unittest.TestCase):
    def setUp(self):
        self.person = Person('Pasha', 2004, 'Minsk, Molodzehnaya st., 9')

    def test_init(self):
        self.assertEqual(self.person.name, 'Pasha')
        self.assertEqual(self.person.yob, 2004)
        self.assertEqual(self.person.address, 'Minsk, Molodzehnaya st., 9')

    @patch('datetime.datetime')
    def test_get_age(self, mock_datetime):
        mock_datetime.now.return_value = datetime(2026, 3, 18)
        self.assertEqual(self.person.get_age(), 22)

    def test_get_name(self):
        self.assertEqual(self.person.get_name(), 'Pasha')

    def test_set_name(self):
        self.person.set_name('NewName')
        self.assertEqual(self.person.name, 'NewName')

    def test_set_address(self):
        self.person.set_address('New Address')
        self.assertEqual(self.person.address, 'New Address')

    def test_get_address(self):
        self.assertEqual(self.person.get_address(), 'Minsk, Molodzehnaya st., 9')

    def test_is_homeless(self):
        homeless_person = Person('igor', 1990, '')
        self.assertTrue(homeless_person.is_homeless())
        self.assertFalse(self.person.is_homeless())
