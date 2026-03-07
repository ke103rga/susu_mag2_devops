#!/usr/bin/env python3
"""
Скрипт для запуска всех тестов игры в боулинг.
Предполагается, что все файлы находятся в одной директории.
"""

import unittest
import sys


def run_all_tests():
    """Запуск всех тестов из всех тестовых модулей"""
    print("=" * 70)
    print("ЗАПУСК ТЕСТОВ ДЛЯ ИГРЫ В БОУЛИНГ")
    print("=" * 70)

    # Создаем загрузчик тестов
    loader = unittest.TestLoader()

    # Список тестовых модулей для запуска
    test_modules = [
        'test_frame',
        'test_game_basic',
        'test_game_advanced',
    ]

    # Создаем тестовый набор
    suite = unittest.TestSuite()

    # Добавляем тесты из каждого модуля
    for module_name in test_modules:
        try:
            # Импортируем модуль
            __import__(module_name)
            module = sys.modules[module_name]

            # Загружаем тесты из модуля
            module_tests = loader.loadTestsFromModule(module)
            suite.addTest(module_tests)

            print(f"  + Загружен модуль: {module_name}")
        except ImportError as e:
            print(f"  ! Ошибка загрузки модуля {module_name}: {e}")

    print("-" * 70)

    # Запускаем тесты
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("=" * 70)
    print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:")
    print(f"  Запущено тестов: {result.testsRun}")
    print(f"  Успешно: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"  Ошибки: {len(result.errors)}")
    print(f"  Неудачи: {len(result.failures)}")
    print("=" * 70)

    # Возвращаем код ошибки, если есть проблемы
    return len(result.failures) + len(result.errors)


def demonstrate_game():
    """Демонстрация работы игры с примерами"""
    from core import Game

    print("\nДЕМОНСТРАЦИЯ РАБОТЫ ПРОГРАММЫ:")
    print("-" * 70)

    # Пример 1: Обычная игра
    print("\n1. Обычная игра без страйков и спэров:")
    game1 = Game()
    throws1 = [5, 4, 7, 2, 3, 6, 8, 1, 4, 5, 2, 3, 6, 3, 7, 2, 5, 4, 3, 2]
    for pins in throws1:
        game1.add(pins)
    print(f"   Броски: {throws1}")
    print(f"   Итоговый счет: {game1.get_score()}")

    # Пример 2: Игра со спэрами
    print("\n2. Игра со спэрами:")
    game2 = Game()
    throws2 = [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]
    for pins in throws2:
        game2.add(pins)
    print(f"   Броски: {throws2[:10]}... (всего {len(throws2)} бросков)")
    print(f"   Итоговый счет: {game2.get_score()}")

    # Пример 3: Идеальная игра
    print("\n3. Идеальная игра (12 страйков):")
    game3 = Game()
    for i in range(12):
        game3.add(10)
    print(f"   Броски: 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10")
    print(f"   Итоговый счет: {game3.get_score()}")

    # Пример 4: Смешанная игра
    print("\n4. Смешанная игра (страйки и спэры):")
    game4 = Game()
    throws4 = [10, 7, 2, 5, 5, 10, 8, 1, 10, 10, 5, 5, 10]
    for pins in throws4:
        game4.add(pins)
    print(f"   Броски: {throws4}")
    print(f"   Итоговый счет: {game4.get_score}")


if __name__ == '__main__':
    # Запускаем тесты
    exit_code = run_all_tests()