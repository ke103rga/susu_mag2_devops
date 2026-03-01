from .calculator import Calculator
from core import Parser
from core.operations import *
from .output_handler import OutputHandler


class CalculatorApp:
    """Координирует работу всех компонентов"""

    def __init__(self):
        self._parser = Parser()
        self._calculator = Calculator()
        self._output = OutputHandler()

        # Регистрация всех доступных операций (OCP - легко добавить новые)
        self._register_operations()

    def _register_operations(self):
        """Регистрация операций (закрыто для модификации, открыто для расширения)"""
        # Бинарные операции
        self._parser.register_binary(Addition())
        self._parser.register_binary(Subtraction())
        self._parser.register_binary(Multiplication())
        self._parser.register_binary(Division())

        # Унарные операции
        self._parser.register_unary(SquareRoot())
        self._parser.register_unary(Square())

    def run(self):
        """Запускает основной цикл программы"""
        while True:
            print('Введите математичесикое выражение > ', end='')
            try:
                expression = input().strip()
                if not expression:
                    continue

                operation, args = self._parser.parse(expression)
                result = self._calculator.calculate(operation, args)
                self._output.show_result(result)

            except EOFError:
                break
            except (ValueError, ZeroDivisionError) as e:
                self._output.show_error(str(e))
            except Exception:
                self._output.show_error("Ошибка ввода!")