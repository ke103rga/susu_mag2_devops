import unittest

from math_utils import MathUtils


class TestMathUtils(unittest.TestCase):
    """Тесты для класса MathUtils"""

    def test_first_fibonacci_number(self):
        """Тест: первое число Фибоначчи должно быть 0"""
        result = MathUtils.fibonacci(0)
        self.assertEqual(result, 0)

    def test_second_fibonacci_number(self):
        """Тест: второе число Фибоначчи должно быть 1"""
        result = MathUtils.fibonacci(1)
        self.assertEqual(result, 1)

    def test_third_fibonacci_number(self):
        """Тест: третье число Фибоначчи должно быть 1"""
        result = MathUtils.fibonacci(2)
        self.assertEqual(result, 1)

    def test_fourth_fibonacci_number(self):
        """Тест: четвертое число Фибоначчи (n=3) должно быть 2"""
        result = MathUtils.fibonacci(3)
        self.assertEqual(result, 2)

    def test_fifth_fibonacci_number(self):
        """Тест: пятое число Фибоначчи (n=4) должно быть 3"""
        result = MathUtils.fibonacci(4)
        self.assertEqual(result, 3)

    def test_sixth_fibonacci_number(self):
        """Тест: шестое число Фибоначчи (n=5) должно быть 5"""
        result = MathUtils.fibonacci(5)
        self.assertEqual(result, 5)

    def test_tenth_fibonacci_number(self):
        """Тест: десятое число Фибоначчи (n=9) должно быть 34"""
        result = MathUtils.fibonacci(9)
        self.assertEqual(result, 34)

    def test_negative_input(self):
        """Тест: отрицательный номер должен вызывать исключение"""
        with self.assertRaises(ValueError):
            MathUtils.fibonacci(-1)


if __name__ == '__main__':
    unittest.main()
