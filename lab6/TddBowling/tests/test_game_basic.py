"""
Базовые тесты для класса Game из методички
"""

import unittest
from core import Game


class TestGameBasic(unittest.TestCase):
    """Базовые тесты для класса Game"""

    def setUp(self):
        """Создание новой игры перед каждым тестом"""
        self.g = Game()

    def test_one_throw(self):
        """Тест одного броска"""
        self.g.add(5)
        self.assertEqual(5, self.g.get_score())
        self.assertEqual(1, self.g.get_current_frame())

    def test_two_throws_no_mark(self):
        """Тест двух бросков без страйка или спэра"""
        self.g.add(5)
        self.g.add(4)
        self.assertEqual(9, self.g.get_score())
        self.assertEqual(2, self.g.get_current_frame())

    def test_four_throws_no_mark(self):
        """Тест четырех бросков без страйка или спэра (2 фрейма)"""
        self.g.add(5)
        self.g.add(4)
        self.g.add(7)
        self.g.add(2)
        self.assertEqual(18, self.g.get_score())
        self.assertEqual(9, self.g.get_score_for_frame(1))
        self.assertEqual(18, self.g.get_score_for_frame(2))
        self.assertEqual(3, self.g.get_current_frame())

    def test_simple_spare(self):
        """Тест простого спэра"""
        self.g.add(3)
        self.g.add(7)  # Спэр
        self.g.add(3)  # Первый бросок следующего фрейма (бонус)
        self.assertEqual(13, self.g.get_score_for_frame(1))
        self.assertEqual(2, self.g.get_current_frame())

    def test_simple_frame_after_spare(self):
        """Тест фрейма после спэра"""
        self.g.add(3)
        self.g.add(7)  # Спэр в первом фрейме
        self.g.add(3)
        self.g.add(2)  # Второй фрейм
        self.assertEqual(13, self.g.get_score_for_frame(1))
        self.assertEqual(18, self.g.get_score_for_frame(2))
        self.assertEqual(18, self.g.get_score())
        self.assertEqual(3, self.g.get_current_frame())