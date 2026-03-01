from ..operation_interface import UnaryOperation


class Square(UnaryOperation):
    def get_identifier(self) -> str:
        return 'sqr'

    def _execute_unary(self, a: float) -> float:
        return a ** 2
