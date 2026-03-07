from estate import EstateType, Estate
from calculation_facade import  CalculationFacade


def main():
    # Создаем фасад
    facade = CalculationFacade()

    # Создаем разные объекты недвижимости
    econom_apt = Estate(
        estate_type=EstateType.ECONOM,
        area=65,
        residents=3,
        rooms=2
    )

    elite_apt = Estate(
        estate_type=EstateType.ELITE,
        area=120,
        value=15000000,
        residents=4,
        rooms=4,
        has_pool=True,
        has_security=True
    )

    country_house = Estate(
        estate_type=EstateType.COUNTRY_HOUSE,
        area=1500,  # 15 соток
        rooms=6
    )

    commercial = Estate(
        estate_type=EstateType.COMMERCIAL,
        area=200,
        value=5000000,
        business_type="retail"
    )

    # Рассчитываем страховые взносы
    properties = [econom_apt, elite_apt, country_house, commercial]

    print("=" * 60)
    print("РАСЧЕТ СТРАХОВЫХ ВЗНОСОВ ДЛЯ РАЗНЫХ ТИПОВ НЕДВИЖИМОСТИ")
    print("=" * 60)

    for prop in properties:
        print(f"\nТип: {prop.type.value.upper()}")

        # Обычный расчет
        insurance = facade.calculate_insurance(prop)
        print(f"Страховой взнос: {insurance} руб.")

        # Расчет со скидкой
        insurance_disc = facade.calculate_with_discount(prop, 10)
        print(f"Со скидкой 10%: {insurance_disc} руб.")

        # Детали расчета
        details = facade.get_calculation_details(prop)
        print(f"Метод расчета: {details['calculation_method']}")


if __name__ == "__main__":
    main()
