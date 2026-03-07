from .calculator import InsuranceCalculator


class CommercialPropertyCalculator(InsuranceCalculator):
    """
    Калькулятор для коммерческой недвижимости
    Учитывает тип бизнеса, площадь и оценочную стоимость
    """

    def calculate(self, estate):
        # Базовый расчет
        base_insurance = estate.area * 10

        # Корректировка по типу бизнеса
        business_multipliers = {
            "office": 1.0,
            "retail": 1.3,
            "warehouse": 1.1,
            "manufacturing": 1.5,
            "cafe": 1.4
        }

        multiplier = business_multipliers.get(estate.business_type, 1.2)
        insurance = base_insurance * multiplier

        # Учет стоимости оборудования (через оценочную стоимость)
        if estate.value > 0:
            insurance += estate.value * 0.01

        return round(insurance, 2)
