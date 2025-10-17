import unittest
from main_2 import check_month


class TestMain2(unittest.TestCase):

    def test_month_params(self):
        params = (
            (2, 'Зима'),
            (5, 'Весна'),
            (6, 'Лето'),
            (11, 'Осень'),
            (13, 'Некорректный номер месяца'),
        )
        for i, (month, expected) in enumerate(params):
            with self.subTest(i):
                result = check_month(month)
                self.assertEqual(expected, result)


