from typing import Dict, List
from flask import request as FlaskRequest
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError
from src.errors.http_bad_request import HttpBadRequestError

class Calculator3:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: FlaskRequest) -> Dict:
        body = request.json
        input_data = self.__validate_body(body)

        variance = self.__caculate_variance(input_data)
        multiplication = self.__calculate_multiplication(input_data)

        self.__verify_results(variance, multiplication)

        response = self.__format_result(variance)
        return response


    def __validate_body(self, body: Dict) -> float:
        if "numbers" not in body:
            raise HttpUnprocessableEntityError("Body mal formatado!")

        input_data = body["numbers"]
        return input_data

    def __caculate_variance(self, numbers: List[float]) -> float:
        variance = self.__driver_handler.variance(numbers)
        return variance

    def __calculate_multiplication(self, numbers: List[float]) -> float:
        multiplication = 1
        for number in numbers: multiplication *= number
        
        return multiplication

    def __verify_results(self, variance: float, multiplication: float) -> float:
        if variance < multiplication:
            raise HttpBadRequestError("Falha no processo: Variância menor que multiplicação!")

    def __format_result(self, variance: float) -> Dict:
        return {
            "data": {
                "calculator": 3,
                "result": round(variance, 2),
                "success": True
            }
        }