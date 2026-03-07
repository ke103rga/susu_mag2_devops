from core import Game


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    g = Game()
    for _ in range(9):
        g.add(10)  # Страйки для простоты

    # 10-й фрейм
    g.add(5)
    g.add(5)  # Спэр
    g.add(10)  # Бонусный бросок (страйк)

    # Ожидаемый счет: 9 страйков * 30 = 270, плюс 5+5+10=20
    # Итого: 290
    expected = 270 + 20
