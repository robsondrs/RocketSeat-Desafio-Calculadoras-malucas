from .calculator_2 import Calculator2
from typing import Dict, List
from src.drivers.numpy_handler import NumpyHandler

class MockRequest:
    def __init__(self, body: Dict):
        self.json = body

class MockDriverHandler:
    def standard_derivation(self, numbers: List[float]) -> float:
        return 3

def test_calculate_integration():
    mock_request = MockRequest({ "numbers": [1.456, 2.455, 3.48, 4.56, 5.67] })
    driver_handler = NumpyHandler()

    calculator_2 = Calculator2(driver_handler)
    response = calculator_2.calculate(mock_request)

    assert isinstance(response, dict)
    assert response == {'data': {'calculator': 2, 'result': 0.08}}

def test_calculate():
    mock_request = MockRequest({ "numbers": [1.456, 2.455, 3.48, 4.56, 5.67] })
    driver_handler = MockDriverHandler()

    calculator_2 = Calculator2(driver_handler)
    response = calculator_2.calculate(mock_request)

    assert isinstance(response, dict)
    assert response == {'data': {'calculator': 2, 'result': 0.33}}