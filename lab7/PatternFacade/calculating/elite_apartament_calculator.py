from .calculator import InsuranceCalculator


class EliteApartmentCalculator(InsuranceCalculator):
    """
    Калькулятор для элитных квартир
    Учитывает оценочную стоимость, наличие охраны и бассейна
    """

    def calculate(self, estate):
        # Базовый процент от оценочной стоимости
        base_percent = 0.02
        insurance = estate.value * base_percent

        # Дополнительные факторы
        if estate.has_security:
            insurance *= 0.9  # скидка при наличии охраны

        if estate.has_pool:
            insurance *= 1.3  # надбавка за бассейн

        return round(insurance, 2)