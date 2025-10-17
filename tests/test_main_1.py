import unittest
from main_1 import check_triangle


class TestMain1(unittest.TestCase):

    def test_triangle_params(self):
        params = (
            (5, 7, 7, 'Равнобедренный треугольник'),
            (3, 4, 5, 'Разносторонний треугольник'),
            (17, 17, 17, 'Равносторонний треугольник'),
            (17, 1, 9, 'Треугольник не существует'),
        )
        for i, (a, b, c, expected) in enumerate(params):
            with self.subTest(i):
                result = check_triangle(a, b, c)
                self.assertEqual(expected, result)
