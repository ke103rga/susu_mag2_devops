"""
Расширенные тесты для класса Game с проверкой всех правил боулинга
"""

import unittest
from core import Game


class TestGameStrikes(unittest.TestCase):
    """Тесты для игр со страйками"""

    def setUp(self):
        self.g = Game()

    def test_single_strike(self):
        """Тест одного страйка"""
        self.g.add(10)  # Страйк
        self.g.add(3)
        self.g.add(4)

        # Счет за первый фрейм: 10 + 3 + 4 = 17
        self.assertEqual(17, self.g.get_score_for_frame(1))

        # Счет за второй фрейм: 3 + 4 = 7
        self.assertEqual(24, self.g.get_score_for_frame(2))

        self.assertEqual(24, self.g.get_score())

    def test_two_strikes_in_a_row(self):
        """Тест двух страйков подряд"""
        self.g.add(10)  # Страйк
        self.g.add(10)  # Страйк
        self.g.add(5)
        self.g.add(3)

        # Счет за первый фрейм: 10 + 10 + 5 = 25
        self.assertEqual(25, self.g.get_score_for_frame(1))

        # Счет за второй фрейм: 10 + 5 + 3 = 18
        self.assertEqual(43, self.g.get_score_for_frame(2))

        # Счет за третий фрейм: 5 + 3 = 8
        self.assertEqual(51, self.g.get_score())

    def test_three_strikes_in_a_row(self):
        """Тест трех страйков подряд"""
        self.g.add(10)  # Страйк
        self.g.add(10)  # Страйк
        self.g.add(10)  # Страйк
        self.g.add(5)
        self.g.add(3)

        # Счет за первый фрейм: 10 + 10 + 10 = 30
        self.assertEqual(30, self.g.get_score_for_frame(1))

        # Счет за второй фрейм: 10 + 10 + 5 = 25
        self.assertEqual(55, self.g.get_score_for_frame(2))

        # Счет за третий фрейм: 10 + 5 + 3 = 18
        self.assertEqual(73, self.g.get_score_for_frame(3))

    def test_all_strikes_perfect_game(self):
        """Тест идеальной игры (12 страйков)"""
        for _ in range(12):
            self.g.add(10)

        self.assertEqual(300, self.g.get_score())

    def test_strike_in_tenth_frame(self):
        """Тест страйка в 10-м фрейме"""
        # Заполняем первые 9 фреймов
        for _ in range(9):
            self.g.add(10)  # 9 страйков

        # 10-й фрейм
        self.g.add(10)  # Страйк
        self.g.add(10)  # Первый бонусный бросок
        self.g.add(10)  # Второй бонусный бросок

        self.assertEqual(300, self.g.get_score())


class TestGameSpares(unittest.TestCase):
    """Тесты для игр со спэрами"""

    def setUp(self):
        self.g = Game()

    def test_multiple_spares(self):
        """Тест нескольких спэров подряд"""
        self.g.add(5)
        self.g.add(5)  # Спэр
        self.g.add(5)
        self.g.add(5)  # Спэр
        self.g.add(5)
        self.g.add(5)  # Спэр

        # Счет за первый фрейм: 5+5 + следующий первый бросок(5) = 15
        self.assertEqual(15, self.g.get_score_for_frame(1))

        # Счет за второй фрейм: 5+5 + следующий первый бросок(5) = 15
        # Общий счет после двух фреймов: 15 + 15 = 30
        self.assertEqual(30, self.g.get_score_for_frame(2))

        # Счет за третий фрейм: 5+5 = 10 (нет следующего броска для подсчета)
        # В текущей игре есть следующий бросок, но тест показывает логику
        self.g.add(5)  # Добавим еще один бросок, чтобы закрыть третий фрейм
        self.assertEqual(50, self.g.get_score())

    def test_all_spares_game(self):
        """Тест игры из одних спэров"""
        # 9 фреймов со спэрами
        for _ in range(9):
            self.g.add(5)
            self.g.add(5)

        # 10-й фрейм со спэром
        self.g.add(5)
        self.g.add(5)  # Спэр в 10-м
        self.g.add(5)  # Бонусный бросок

        # Каждый из первых 9 фреймов: 10 + следующий первый бросок(5) = 15
        # 9 фреймов: 9 * 15 = 135
        # 10-й фрейм: 5 + 5 + 5 = 15
        # Итого: 150
        self.assertEqual(150, self.g.get_score())

    def test_spare_in_tenth_frame(self):
        """Тест спэра в 10-м фрейме"""
        # Заполняем первые 9 фреймов
        for _ in range(9):
            self.g.add(10)  # Страйки для простоты

        # 10-й фрейм
        self.g.add(5)
        self.g.add(5)  # Спэр
        self.g.add(10)  # Бонусный бросок (страйк)

        # Ожидаемый счет: 9 страйков * 30 = 270, плюс 5+5+10=20
        # Итого: 290
        expected = 270 + 20
        self.assertEqual(expected, self.g.get_score())


class TestGameMixed(unittest.TestCase):
    """Тесты для смешанных игр"""

    def setUp(self):
        self.g = Game()

    def test_mixed_game_1(self):
        """Тест смешанной игры из примера в методичке"""
        # Фрейм 1: 5, 4 = 9
        self.g.add(5)
        self.g.add(4)

        # Фрейм 2: 7, 2 = 9 (общий 18)
        self.g.add(7)
        self.g.add(2)

        # Фрейм 3: 3, 7 (спэр) = 10 + следующий первый бросок
        self.g.add(3)
        self.g.add(7)

        # Фрейм 4: 3, 2 = 5
        self.g.add(3)
        self.g.add(2)

        # Счет по фреймам:
        # 1: 9
        # 2: 18
        # 3: 18 + (10 + 3) = 31
        # 4: 31 + 5 = 36
        self.assertEqual(36, self.g.get_score())

    def test_mixed_game_2(self):
        """Тест более сложной смешанной игры"""
        # Фрейм 1: 10 (страйк)
        self.g.add(10)

        # Фрейм 2: 7, 2
        self.g.add(7)
        self.g.add(2)

        # Фрейм 3: 5, 5 (спэр)
        self.g.add(5)
        self.g.add(5)

        # Фрейм 4: 10 (страйк)
        self.g.add(10)

        # Фрейм 5: 8, 1
        self.g.add(8)
        self.g.add(1)

        # Расчет:
        # Фрейм 1: 10 + 7 + 2 = 19
        # Фрейм 2: 7 + 2 = 9 (общий 28)
        # Фрейм 3: 10 + 10 = 20 (общий 48)
        # Фрейм 4: 10 + 8 + 1 = 19 (общий 67)
        # Фрейм 5: 8 + 1 = 9 (общий 76)
        self.assertEqual(76, self.g.get_score())

    def test_tenth_frame_complex(self):
        """Тест сложного 10-го фрейма"""
        # Заполняем первые 9 фреймов
        for _ in range(9):
            self.g.add(10)

        # 10-й фрейм: страйк, потом 5, потом 5 (спэр в бонусных)
        self.g.add(10)
        self.g.add(5)
        self.g.add(5)

        # Ожидаемый счет: 9 страйков * 30 = 270, плюс 10+5+5=20
        self.assertEqual(290, self.g.get_score())


class TestGameEdgeCases(unittest.TestCase):
    """Тесты для граничных случаев"""

    def setUp(self):
        self.g = Game()

    def test_all_zeros(self):
        """Тест игры с нулевыми бросками"""
        for _ in range(20):
            self.g.add(0)

        self.assertEqual(0, self.g.get_score())

    def test_all_ones(self):
        """Тест игры с одними единицами"""
        for _ in range(20):
            self.g.add(1)

        self.assertEqual(20, self.g.get_score())

    def test_game_not_completed(self):
        """Тест незавершенной игры"""
        self.g.add(10)
        self.g.add(10)
        self.g.add(10)

        # Игра не завершена, должно быть 4 фрейма
        self.assertEqual(4, self.g.get_current_frame())
        # Счет доступен для завершенных фреймов
        self.assertEqual(30, self.g.get_score_for_frame(1))