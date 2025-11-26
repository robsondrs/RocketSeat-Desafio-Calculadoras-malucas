from src.calculators.calculator_4 import Calculator4
from src.drivers.numpy_handler import NumpyHandler

def create_calculator4() -> Calculator4:
    driver_handler = NumpyHandler()
    return Calculator4(driver_handler)