class Throw:
    """Класс, представляющий один бросок"""

    def __init__(self, pins):
        """
        Инициализация броска

        Args:
            pins (int): Количество сбитых кеглей (0-10)
        """
        self.pins = pins