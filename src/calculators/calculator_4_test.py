from .calculator_4 import Calculator4
from typing import Dict, List
from pytest import raises

class MockRequest:
    def __init__(self, body: Dict):
        self.json = body


class MockDriverHandler:
    def arithmetic_mean(self, numbers: List[float]) -> float:
        return 2.5

def test_calculate_with_body_error():
    mock_request = MockRequest({ "numbersss": [1,2,3,4,5] })
    driver_handler = MockDriverHandler()

    calculator_4 = Calculator4(driver_handler)
    with raises(Exception) as exception_info:
        response = calculator_4.calculate(mock_request)
        
    assert str(exception_info.value) == "Body mal formatado!"


def test_calculate():
    mock_request = MockRequest({ "numbers": [2,3,2,3] })
    driver_handler = MockDriverHandler()

    calculator_4 = Calculator4(driver_handler)
    response = calculator_4.calculate(mock_request)
        
    assert response == {'data': {'calculator': 4, 'result': 2.5, 'success': True}}
