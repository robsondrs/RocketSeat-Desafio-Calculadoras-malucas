from flask import Blueprint, request, jsonify
from src.main.factories.calculator1_factory import create_calculator1
from src.main.factories.calculator2_factory import create_calculator2
from src.main.factories.calculator3_factory import create_calculator3
from src.main.factories.calculator4_factory import create_calculator4
from src.errors.error_controller import handle_errors

calc_route_bp = Blueprint('calc_routes', __name__)

@calc_route_bp.route('/calculator/1', methods=['POST'])
def calculator_1():
    try:
        calculator = create_calculator1()
        response = calculator.calculate(request)

        return jsonify(response)
    except Exception as e:
        error = handle_errors(e)
        return jsonify(error['body']), error["status_code"]

@calc_route_bp.route('/calculator/2', methods=['POST'])
def calculator_2():
    try:
        calculator = create_calculator2()
        response = calculator.calculate(request)

        return jsonify(response)
    except Exception as e:
        error = handle_errors(e)
        return jsonify(error['body']), error["status_code"]

@calc_route_bp.route('/calculator/3', methods=['POST'])
def calculator_3():
    try:
        calculator = create_calculator3()
        response = calculator.calculate(request)

        return jsonify(response)    
    except Exception as e:
        error = handle_errors(e)
        return jsonify(error['body']), error["status_code"]

@calc_route_bp.route('/calculator/4', methods=['POST'])
def calculator_4():
    try:
        calculator = create_calculator4()
        response = calculator.calculate(request)

        return jsonify(response)
    except Exception as e:
        error = handle_errors(e)
        return jsonify(error['body']), error["status_code"]