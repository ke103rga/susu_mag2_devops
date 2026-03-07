from singletone import Singleton


def main():
    """
    Демонстрация работы паттерна Singleton
    (соответствует шагам 7-12 из методички)
    """

    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ ПАТТЕРНА SINGLETON")
    print("=" * 60)

    # Шаг 7: Создаем первый экземпляр через get_instance()
    # (аналог Singleton singleObject = Singleton.GetInstance() в C#)
    single_object = Singleton.get_instance()
    print("\nСоздан первый объект через get_instance()")

    # Шаг 8: Устанавливаем значение true и выводим
    single_object.flag = True
    print(f"Установили flag = {single_object.flag}")
    print(f"flag первого объекта: {single_object.flag}")

    # Шаг 9: Запуск (вывод результатов)
    print("\nРезультат после первой установки:")
    print(f"single_object.flag = {single_object.flag}")

    # Шаг 10: Пытаемся создать второй экземпляр
    # (аналог Singleton singleObject1 = Singleton.GetInstance() в C#)
    single_object1 = Singleton.get_instance()
    print("\nСоздаем 'второй' объект через get_instance()")

    # Устанавливаем false для "второго" объекта
    single_object1.flag = False
    print(f"Установили flag = {single_object1.flag} для 'второго' объекта")

    # Шаг 11: Снова выводим значение flag первого объекта
    print("\nСнова проверяем flag первого объекта:")
    print(f"single_object.flag = {single_object.flag}")

    # Шаг 12: Запуск и финальный результат
    print("\nФИНАЛЬНЫЙ РЕЗУЛЬТАТ:")
    print(f"single_object.flag = {single_object.flag}")
    print(f"single_object1.flag = {single_object1.flag}")

    # Проверяем, что это действительно один и тот же объект
    print(f"\nПРОВЕРКА: single_object is single_object1? {single_object is single_object1}")
    print(f"ID первого объекта: {id(single_object)}")
    print(f"ID второго объекта: {id(single_object1)}")

    # Дополнительная демонстрация: создание через прямой вызов
    print("\n" + "=" * 60)
    print("ДОПОЛНИТЕЛЬНАЯ ДЕМОНСТРАЦИЯ")
    print("=" * 60)

    # Пытаемся создать объект через прямой вызов конструктора
    try:
        single_object2 = Singleton()
        print("\nСоздан объект через прямой вызов Singleton()")
        print(f"single_object2.flag = {single_object2.flag}")
        print(f"Это тот же объект? {single_object is single_object2}")
    except Exception as e:
        print(f"\nОшибка при создании через конструктор: {e}")


if __name__ == "__main__":
    main()
