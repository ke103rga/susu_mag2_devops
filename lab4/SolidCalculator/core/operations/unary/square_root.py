import math

from ..operation_interface import UnaryOperation


class SquareRoot(UnaryOperation):
    def get_identifier(self) -> str:
        return 'sqrt'

    def _execute_unary(self, a: float) -> float:
        if a < 0:
            raise ValueError("Невозможно извлечь корень из отрицательного числа")
        return math.sqrt(a)
