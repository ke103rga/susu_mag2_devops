from .calculator import InsuranceCalculator


class CountryHouseCalculator(InsuranceCalculator):
    """
    Калькулятор для загородных домов
    Учитывает площадь, количество построек и удаленность
    """

    def calculate(self, estate):
        # Базовая ставка за сотку (100 кв.м)
        base_rate_per_hundred = 200
        hundreds = estate.area / 100

        insurance = hundreds * base_rate_per_hundred

        # Учет количества комнат
        insurance += estate.rooms * 50

        return round(insurance, 2)
