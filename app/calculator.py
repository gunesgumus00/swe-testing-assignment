from core.logic import add, subtract, multiply, divide

class CalculatorApp:
    def __init__(self):
        self.display = "0"
        self.pending_operator = None
        self.stored_value = None
        self.is_new_input = True

    def input_digit(self, digit: str):
        if self.is_new_input:
            self.display = digit
            self.is_new_input = False
        else:
            if self.display == "0":
                self.display = digit
            else:
                self.display += digit

    def set_operator(self, operator: str):
        if self.stored_value is not None and not self.is_new_input:
            self.calculate()
        self.stored_value = float(self.display)
        self.pending_operator = operator
        self.is_new_input = True

    def calculate(self):
        if self.pending_operator is None or self.stored_value is None:
            return

        current_val = float(self.display)
        try:
            if self.pending_operator == '+':
                result = add(self.stored_value, current_val)
            elif self.pending_operator == '-':
                result = subtract(self.stored_value, current_val)
            elif self.pending_operator == '*':
                result = multiply(self.stored_value, current_val)
            elif self.pending_operator == '/':
                result = divide(self.stored_value, current_val)
            else:
                return

            if result.is_integer():
                self.display = str(int(result))
            else:
                self.display = str(result)
                
            self.stored_value = None
            self.pending_operator = None
            self.is_new_input = True
        except ValueError as e:
            self.display = "Error"
            self.stored_value = None
            self.pending_operator = None
            self.is_new_input = True

    def clear(self):
        self.display = "0"
        self.pending_operator = None
        self.stored_value = None
        self.is_new_input = True