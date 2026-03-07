class MathUtils:
    """Утилиты для математических операций"""

    @staticmethod
    def fibonacci(n):
        """
        Возвращает n-е число Фибоначчи
        Последовательность: F(0)=0, F(1)=1, F(2)=1, F(3)=2, ...
        """
        if n < 0:
            raise ValueError("Номер числа Фибоначчи не может быть отрицательным")

        if n == 0:
            return 0
        elif n == 1:
            return 1

        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
