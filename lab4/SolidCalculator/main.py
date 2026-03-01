from app import CalculatorApp
from core.operations import Addition


if __name__ == "__main__":
    app = CalculatorApp()
    app.run()
    # operation = Addition()
    # result = operation.execute([5, 3])  # Вызовет BinaryOperation.execute()
    # print(result)