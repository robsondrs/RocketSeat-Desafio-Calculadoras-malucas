from src.calculators.calculator_3 import Calculator3
from src.drivers.numpy_handler import NumpyHandler

def create_calculator3() -> Calculator3:
    driver_handler = NumpyHandler()
    return Calculator3(driver_handler)