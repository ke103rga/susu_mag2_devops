from ..operation_interface import BinaryOperation


class Division(BinaryOperation):
    def get_identifier(self) -> str:
        return '/'

    def _execute_binary(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError('Невозможно выполнить деление на ноль!')
        return a / b
