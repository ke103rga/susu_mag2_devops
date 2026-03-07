from abc import ABC, abstractmethod


# Абстрактный базовый класс для всех калькуляторов
class InsuranceCalculator(ABC):
    """Базовый класс для всех калькуляторов страховых взносов"""

    @abstractmethod
    def calculate(self, estate):
        """Рассчитать сумму страхового взноса"""
        pass
