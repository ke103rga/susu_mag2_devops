from .calculator import InsuranceCalculator


# Конкретные калькуляторы для разных типов недвижимости
class EconomApartmentCalculator(InsuranceCalculator):
    """
    Калькулятор для эконом-квартир
    Учитывает площадь и количество проживающих
    """

    def calculate(self, estate):
        base_rate = 0.5  # базовая ставка за кв.м
        resident_factor = 1 + (estate.residents * 0.1)  # коэффициент за проживающих

        insurance = estate.area * base_rate * resident_factor
        return round(insurance, 2)
