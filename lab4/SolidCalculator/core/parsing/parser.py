import re

from ..operations.operation_interface import UnaryOperation, BinaryOperation


class Parser:
    """Отвечает за разбор входной строки (SRP)"""

    def __init__(self):
        self._binary_operations = {}
        self._unary_operations = {}

    def register_binary(self, operation: BinaryOperation):
        """Регистрация бинарной операции"""
        self._binary_operations[operation.get_identifier()] = operation

    def register_unary(self, operation: UnaryOperation):
        """Регистрация унарной операции"""
        self._unary_operations[operation.get_identifier()] = operation

    def parse(self, expression: str):
        """Разбирает выражение и возвращает операцию и операнды"""
        # expression = expression.replace(' ', '')
        expression = ''.join(expression.split())

        # Проверка на унарные операции
        for name, operation in self._unary_operations.items():
            pattern = rf'^{name}\(([^)]+)\)$'
            match = re.match(pattern, expression)
            if match:
                try:
                    arg = float(match.group(1))
                except ValueError:
                    raise ValueError("Ошибка ввода!")
                return operation, [arg]

        # Проверка на бинарные операции
        for symbol, operation in self._binary_operations.items():
            if symbol in expression:
                parts = expression.split(symbol)
                if len(parts) == 2:
                    try:
                        a = float(parts[0])
                        b = float(parts[1])
                    except ValueError:
                        raise ValueError("Ошибка ввода!")
                    return operation, [a, b]

        raise ValueError("Ошибка ввода!")

