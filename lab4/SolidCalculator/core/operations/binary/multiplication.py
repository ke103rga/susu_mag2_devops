from ..operation_interface import BinaryOperation


class Multiplication(BinaryOperation):
    def get_identifier(self) -> str:
        return '*'

    def _execute_binary(self, a: float, b: float) -> float:
        return a * b
