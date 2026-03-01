

class OutputHandler:
    """Отвечает за форматирование вывода (SRP)"""

    def show_result(self, result: float):
        """Выводит результат"""
        print(result)

    def show_error(self, message: str):
        """Выводит сообщение об ошибке"""
        print(message)