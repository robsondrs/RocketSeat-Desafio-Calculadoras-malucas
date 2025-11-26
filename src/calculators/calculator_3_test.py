from .calculator_3 import Calculator3
from typing import Dict, List
from pytest import raises

class MockRequest:
    def __init__(self, body: Dict):
        self.json = body

class MockDriverHandlerError:
    def variance(self, numbers: List[float]) -> float:
        return 3

class MockDriverHandler:
    def variance(self, numbers: List[float]) -> float:
        return 1000000

def test_calculate_with_variance_error():
    mock_request = MockRequest({ "numbers": [1,2,3,4,5] })
    driver_handler = MockDriverHandlerError()

    calculator_3 = Calculator3(driver_handler)
    with raises(Exception) as exception_info:
        response = calculator_3.calculate(mock_request)
        
    assert str(exception_info.value) == "Falha no processo: Variância menor que multiplicação!"


def test_calculate():
    mock_request = MockRequest({ "numbers": [1,1,1,1,100] })
    driver_handler = MockDriverHandler()

    calculator_3 = Calculator3(driver_handler)
    response = calculator_3.calculate(mock_request)
        
    assert response == {'data': {'calculator': 3, 'result': 1000000, 'success': True}}
