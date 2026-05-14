from flask import Flask, render_template, request, jsonify
from calculator_engine import CalculatorEngine

app = Flask(__name__)
calculator = CalculatorEngine()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/calculate', methods=['POST'])
def calculate():
    try:
        data = request.json
        operation = data.get('operation')
        operand = data.get('operand')
        
        if operation == 'number':
            result = calculator.input_number(operand)
        elif operation == 'add':
            result = calculator.add(operand)
        elif operation == 'subtract':
            result = calculator.subtract(operand)
        elif operation == 'multiply':
            result = calculator.multiply(operand)
        elif operation == 'divide':
            result = calculator.divide(operand)
        elif operation == 'equals':
            result = calculator.equals()
        elif operation == 'clear':
            result = calculator.clear()
        elif operation == 'square':
            result = calculator.square()
        elif operation == 'square_root':
            result = calculator.square_root()
        elif operation == 'reciprocal':
            result = calculator.reciprocal()
        elif operation == 'percent':
            result = calculator.percent()
        elif operation == 'change_sign':
            result = calculator.change_sign()
        elif operation == 'decimal':
            result = calculator.add_decimal()
        elif operation == 'sin':
            result = calculator.sin()
        elif operation == 'cos':
            result = calculator.cos()
        elif operation == 'tan':
            result = calculator.tan()
        elif operation == 'log':
            result = calculator.log()
        elif operation == 'ln':
            result = calculator.ln()
        elif operation == 'power':
            result = calculator.power(operand)
        elif operation == 'npv':
            result = calculator.npv(operand)
        elif operation == 'irr':
            result = calculator.irr(operand)
        elif operation == 'pv':
            result = calculator.pv(operand)
        elif operation == 'fv':
            result = calculator.fv(operand)
        elif operation == 'pmt':
            result = calculator.pmt(operand)
        elif operation == 'memory_add':
            result = calculator.memory_add()
        elif operation == 'memory_subtract':
            result = calculator.memory_subtract()
        elif operation == 'memory_recall':
            result = calculator.memory_recall()
        elif operation == 'memory_clear':
            result = calculator.memory_clear()
        else:
            result = {'error': 'Unknown operation'}
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/state', methods=['GET'])
def get_state():
    return jsonify({
        'display': calculator.display,
        'memory': calculator.memory
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
