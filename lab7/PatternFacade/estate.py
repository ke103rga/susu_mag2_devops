from enum import Enum
from abc import ABC, abstractmethod


class EstateType(Enum):
    """Типы недвижимости"""
    ECONOM = "econom"  # Эконом-квартира
    ELITE = "elite"  # Элитная квартира
    COUNTRY_HOUSE = "house"  # Загородный дом
    COMMERCIAL = "commercial"  # Коммерческая недвижимость


class Estate:
    """Класс, представляющий объект недвижимости"""

    def __init__(self, estate_type, area=0, value=0, residents=0, rooms=0,
                 has_pool=False, has_security=False, business_type=None):
        """
        Параметры:
        - estate_type: тип недвижимости (EstateType)
        - area: площадь в кв. метрах
        - value: оценочная стоимость
        - residents: количество проживающих
        - rooms: количество комнат
        - has_pool: наличие бассейна
        - has_security: наличие охраны
        - business_type: тип бизнеса (для коммерческой недвижимости)
        """
        self.type = estate_type
        self.area = area
        self.value = value
        self.residents = residents
        self.rooms = rooms
        self.has_pool = has_pool
        self.has_security = has_security
        self.business_type = business_type

    def get_type(self):
        return self.type
    