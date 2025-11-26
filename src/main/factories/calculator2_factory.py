from src.calculators.calculator_2 import Calculator2
from src.drivers.numpy_handler import NumpyHandler

def create_calculator2() -> Calculator2:
    driver_handler = NumpyHandler()
    return Calculator2(driver_handler)
