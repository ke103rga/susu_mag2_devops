from estate import EstateType
from calculating import (
    EconomApartmentCalculator,
    EliteApartmentCalculator,
    CountryHouseCalculator,
    CommercialPropertyCalculator
)


class CalculationFacade:
    """
    Фасад для расчета страховых взносов
    Предоставляет единый интерфейс для клиентов
    """

    def __init__(self):
        # Инициализация всех калькуляторов
        self.calculators = {
            EstateType.ECONOM: EconomApartmentCalculator(),
            EstateType.ELITE: EliteApartmentCalculator(),
            EstateType.COUNTRY_HOUSE: CountryHouseCalculator(),
            EstateType.COMMERCIAL: CommercialPropertyCalculator()
        }

    def calculate_insurance(self, estate):
        """
        Основной метод для расчета страхового взноса
        Выбирает нужный калькулятор на основе типа недвижимости
        """
        estate_type = estate.get_type()

        if estate_type not in self.calculators:
            raise ValueError(f"Неизвестный тип недвижимости: {estate_type}")

        calculator = self.calculators[estate_type]
        return calculator.calculate(estate)

    def calculate_with_discount(self, estate, discount_percent):
        """
        Расчет со скидкой (например, для постоянных клиентов)
        """
        base_insurance = self.calculate_insurance(estate)
        discount = base_insurance * (discount_percent / 100)
        return round(base_insurance - discount, 2)

    def get_calculation_details(self, estate):
        """
        Получение детальной информации о расчете
        """
        insurance = self.calculate_insurance(estate)

        details = {
            'estate_type': estate.type.value,
            'insurance_amount': insurance,
            'calculation_method': type(self.calculators[estate.type]).__name__
        }

        return details
