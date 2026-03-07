"""
Тесты для класса Frame
"""

import unittest
from core import Frame
    

class TestFrame(unittest.TestCase):
    """Тестирование класса Frame"""

    def test_score_no_throws(self):
        """Тест фрейма без бросков"""
        frame = Frame()
        self.assertEqual(0, frame.pins_sum)
        self.assertEqual(0, frame.first_throw_pins)
        self.assertEqual(0, frame.second_throw_pins)
        self.assertEqual(0, frame.third_throw_pins)

    def test_add_one_throw(self):
        """Тест добавления одного броска"""
        frame = Frame()
        frame.add_throw(5)
        self.assertEqual(5, frame.pins_sum)
        self.assertEqual(5, frame.first_throw_pins)
        self.assertEqual(0, frame.second_throw_pins)

    def test_add_two_throws(self):
        """Тест добавления двух бросков"""
        frame = Frame()
        frame.add_throw(5)
        frame.add_throw(4)
        self.assertEqual(9, frame.pins_sum)
        self.assertEqual(5, frame.first_throw_pins)
        self.assertEqual(4, frame.second_throw_pins)

    def test_is_strike(self):
        """Тест определения страйка"""
        frame = Frame()
        self.assertFalse(frame.is_strike)

        frame.add_throw(10)
        self.assertTrue(frame.is_strike)

        # Добавление второго броска не должно менять статус страйка
        frame.add_throw(0)
        self.assertTrue(frame.is_strike)

    def test_is_spare(self):
        """Тест определения спэра"""
        frame = Frame()
        self.assertFalse(frame.is_spare)

        frame.add_throw(5)
        self.assertFalse(frame.is_spare)

        frame.add_throw(5)
        self.assertTrue(frame.is_spare)

        # Проверка, что страйк не считается спэром
        frame2 = Frame()
        frame2.add_throw(10)
        frame2.add_throw(0)
        self.assertFalse(frame2.is_spare)
        self.assertTrue(frame2.is_strike)

    def test_is_completed(self):
        """Тест флага завершенности фрейма"""
        frame = Frame()
        self.assertFalse(frame.is_completed)

        frame.is_completed = True
        self.assertTrue(frame.is_completed)