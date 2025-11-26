from typing import Dict, List
from flask import request as FlaskRequest
from src.drivers.interfaces.driver_handler_interface import DriverHandlerInterface
from src.errors.http_unprocessable_entity import HttpUnprocessableEntityError

class Calculator4:
    def __init__(self, driver_handler: DriverHandlerInterface) -> None:
        self.__driver_handler = driver_handler

    def calculate(self, request: FlaskRequest) -> Dict:
        body = request.json
        input_data = self.__validate_body(body)

        arithmetic_mean = self.__caculate_arithmetic_mean(input_data)

        response = self.__format_result(arithmetic_mean)
        return response


    def __validate_body(self, body: Dict) -> float:
        if "numbers" not in body:
            raise HttpUnprocessableEntityError("Body mal formatado!")

        input_data = body["numbers"]
        return input_data

    def __caculate_arithmetic_mean(self, numbers: List[float]) -> float:
        arithmetic_mean = self.__driver_handler.arithmetic_mean(numbers)
        return arithmetic_mean


    def __format_result(self, arithmetic_mean: float) -> Dict:
        return {
            "data": {
                "calculator": 4,
                "result": round(arithmetic_mean, 2),
                "success": True
            }
        }