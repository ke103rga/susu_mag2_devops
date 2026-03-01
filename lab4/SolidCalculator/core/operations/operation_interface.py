from abc import ABC, abstractmethod
from typing import List


class Operation(ABC):
    """Базовый интерфейс для всех операций"""

    @abstractmethod
    def execute(self, args: List[float]) -> float:
        """Принимает список аргументов"""
        pass

    @abstractmethod
    def get_identifier(self) -> str:
        """Возвращает идентификатор операции (символ или название)"""
        pass

    @abstractmethod
    def get_argument_count(self) -> int:
        """Возвращает количество требуемых аргументов"""
        pass


class BinaryOperation(Operation):
    """Базовый класс для бинарных операций"""

    def get_argument_count(self) -> int:
        return 2

    def execute(self, args: List[float]) -> float:
        if len(args) != 2:
            raise ValueError("Бинарная операция требует 2 аргумента")
        return self._execute_binary(args[0], args[1])

    @abstractmethod
    def _execute_binary(self, a: float, b: float) -> float:
        pass


class UnaryOperation(Operation):
    """Базовый класс для унарных операций"""

    def get_argument_count(self) -> int:
        return 1

    def execute(self, args: List[float]) -> float:
        if len(args) != 1:
            raise ValueError("Унарная операция требует 1 аргумент")
        return self._execute_unary(args[0])

    @abstractmethod
    def _execute_unary(self, a: float) -> float:
        pass
