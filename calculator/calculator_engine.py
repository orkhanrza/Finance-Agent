import math
from typing import Union, Dict, Any

class CalculatorEngine:
    def __init__(self):
        self.display = "0"
        self.previous = 0
        self.operation = None
        self.memory = 0
        self.new_number = True
        self.cash_flows = []
        
    def input_number(self, num: str) -> Dict[str, Any]:
        """Input a number digit"""
        if self.new_number:
            self.display = str(num)
            self.new_number = False
        else:
            if self.display == "0":
                self.display = str(num)
            else:
                self.display += str(num)
        return {'display': self.display, 'memory': self.memory}
    
    def add_decimal(self) -> Dict[str, Any]:
        """Add decimal point"""
        if '.' not in self.display:
            self.display += '.'
        return {'display': self.display, 'memory': self.memory}
    
    def add(self, operand: float = None) -> Dict[str, Any]:
        """Addition operation"""
        self._perform_pending_operation()
        self.previous = float(self.display)
        self.operation = '+'
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def subtract(self, operand: float = None) -> Dict[str, Any]:
        """Subtraction operation"""
        self._perform_pending_operation()
        self.previous = float(self.display)
        self.operation = '-'
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def multiply(self, operand: float = None) -> Dict[str, Any]:
        """Multiplication operation"""
        self._perform_pending_operation()
        self.previous = float(self.display)
        self.operation = '*'
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def divide(self, operand: float = None) -> Dict[str, Any]:
        """Division operation"""
        self._perform_pending_operation()
        self.previous = float(self.display)
        self.operation = '/'
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def equals(self) -> Dict[str, Any]:
        """Calculate result"""
        self._perform_pending_operation()
        self.operation = None
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def _perform_pending_operation(self) -> None:
        """Perform pending calculation"""
        if self.operation is None:
            return
        
        current = float(self.display)
        
        if self.operation == '+':
            result = self.previous + current
        elif self.operation == '-':
            result = self.previous - current
        elif self.operation == '*':
            result = self.previous * current
        elif self.operation == '/':
            if current == 0:
                self.display = "Error: Division by zero"
                return
            result = self.previous / current
        else:
            result = current
        
        self.display = self._format_result(result)
    
    def _format_result(self, value: float) -> str:
        """Format calculation result"""
        if isinstance(value, complex):
            return str(value)
        
        # Handle very small or very large numbers
        if abs(value) < 0.0001 and value != 0:
            return f"{value:.10e}"
        if abs(value) > 1e10:
            return f"{value:.10e}"
        
        # Round to avoid floating point errors
        rounded = round(value, 10)
        
        # Return as integer if it's a whole number
        if rounded == int(rounded):
            return str(int(rounded))
        
        return str(rounded)
    
    def clear(self) -> Dict[str, Any]:
        """Clear calculator"""
        self.display = "0"
        self.previous = 0
        self.operation = None
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def square(self) -> Dict[str, Any]:
        """Square operation"""
        value = float(self.display)
        result = value ** 2
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def square_root(self) -> Dict[str, Any]:
        """Square root operation"""
        value = float(self.display)
        if value < 0:
            self.display = "Error: Negative value"
            return {'display': self.display, 'memory': self.memory}
        result = math.sqrt(value)
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def reciprocal(self) -> Dict[str, Any]:
        """1/x operation"""
        value = float(self.display)
        if value == 0:
            self.display = "Error: Division by zero"
            return {'display': self.display, 'memory': self.memory}
        result = 1 / value
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def percent(self) -> Dict[str, Any]:
        """Percent operation"""
        value = float(self.display)
        result = value / 100
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def change_sign(self) -> Dict[str, Any]:
        """Change sign (+/-)"""
        value = float(self.display)
        value = -value
        self.display = self._format_result(value)
        return {'display': self.display, 'memory': self.memory}
    
    def sin(self) -> Dict[str, Any]:
        """Sine (assumes degrees)"""
        value = float(self.display)
        radians = math.radians(value)
        result = math.sin(radians)
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def cos(self) -> Dict[str, Any]:
        """Cosine (assumes degrees)"""
        value = float(self.display)
        radians = math.radians(value)
        result = math.cos(radians)
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def tan(self) -> Dict[str, Any]:
        """Tangent (assumes degrees)"""
        value = float(self.display)
        radians = math.radians(value)
        result = math.tan(radians)
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def log(self) -> Dict[str, Any]:
        """Logarithm base 10"""
        value = float(self.display)
        if value <= 0:
            self.display = "Error: Invalid input"
            return {'display': self.display, 'memory': self.memory}
        result = math.log10(value)
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def ln(self) -> Dict[str, Any]:
        """Natural logarithm"""
        value = float(self.display)
        if value <= 0:
            self.display = "Error: Invalid input"
            return {'display': self.display, 'memory': self.memory}
        result = math.log(value)
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def power(self, exponent: float) -> Dict[str, Any]:
        """Power operation (x^y)"""
        value = float(self.display)
        result = value ** exponent
        self.display = self._format_result(result)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def memory_add(self) -> Dict[str, Any]:
        """Add display to memory"""
        self.memory += float(self.display)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def memory_subtract(self) -> Dict[str, Any]:
        """Subtract display from memory"""
        self.memory -= float(self.display)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def memory_recall(self) -> Dict[str, Any]:
        """Recall memory value"""
        self.display = self._format_result(self.memory)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def memory_clear(self) -> Dict[str, Any]:
        """Clear memory"""
        self.memory = 0
        return {'display': self.display, 'memory': self.memory}
    
    # Financial functions
    def npv(self, rate: float, cash_flows: list = None) -> Dict[str, Any]:
        """Net Present Value"""
        if cash_flows is None:
            cash_flows = self.cash_flows
        
        if not cash_flows or rate == -1:
            self.display = "Error: Invalid inputs"
            return {'display': self.display, 'memory': self.memory}
        
        npv_value = 0
        for i, cf in enumerate(cash_flows):
            npv_value += cf / ((1 + rate) ** i)
        
        self.display = self._format_result(npv_value)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def irr(self, cash_flows: list = None) -> Dict[str, Any]:
        """Internal Rate of Return (Newton-Raphson method)"""
        if cash_flows is None:
            cash_flows = self.cash_flows
        
        if not cash_flows:
            self.display = "Error: No cash flows"
            return {'display': self.display, 'memory': self.memory}
        
        # Initial guess
        rate = 0.1
        
        for _ in range(100):
            npv = sum(cf / ((1 + rate) ** i) for i, cf in enumerate(cash_flows))
            dnpv = sum(-i * cf / ((1 + rate) ** (i + 1)) for i, cf in enumerate(cash_flows))
            
            if abs(npv) < 1e-6:
                break
            
            rate = rate - npv / dnpv
        
        self.display = self._format_result(rate * 100)  # Return as percentage
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def pv(self, rate: float, nper: float, pmt: float, fv: float = 0) -> Dict[str, Any]:
        """Present Value"""
        if rate == 0:
            pv_value = -(pmt * nper + fv)
        else:
            pv_value = -(fv / ((1 + rate) ** nper) + pmt * (((1 + rate) ** nper - 1) / (rate * (1 + rate) ** nper)))
        
        self.display = self._format_result(pv_value)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def fv(self, rate: float, nper: float, pmt: float, pv: float = 0) -> Dict[str, Any]:
        """Future Value"""
        if rate == 0:
            fv_value = -(pv + pmt * nper)
        else:
            fv_value = -(pv * (1 + rate) ** nper + pmt * (((1 + rate) ** nper - 1) / rate))
        
        self.display = self._format_result(fv_value)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
    
    def pmt(self, rate: float, nper: float, pv: float, fv: float = 0) -> Dict[str, Any]:
        """Payment"""
        if rate == 0:
            pmt_value = -(pv + fv) / nper
        else:
            pmt_value = -(rate * (fv + pv * (1 + rate) ** nper)) / (((1 + rate) ** nper - 1) * (1 + rate))
        
        self.display = self._format_result(pmt_value)
        self.new_number = True
        return {'display': self.display, 'memory': self.memory}
