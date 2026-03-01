from typing import List

from core import Operation


class Calculator:
    """Выполняет вычисления (SRP)"""

    def calculate(self, operation: Operation, args: List[float]):
        """Выполняет операцию с переданными аргументами"""
        return operation.execute(args)
