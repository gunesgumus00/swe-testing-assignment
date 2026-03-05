from app.calculator import CalculatorApp

def test_integration_addition_flow():
    app = CalculatorApp()
    app.input_digit("5")
    app.set_operator("+")
    app.input_digit("3")
    app.calculate()
    assert app.display == "8"

def test_integration_clear_functionality():
    app = CalculatorApp()
    app.input_digit("9")
    app.set_operator("*")
    app.input_digit("9")
    app.calculate()
    assert app.display == "81"
    
    app.clear()
    assert app.display == "0"
    assert app.pending_operator is None
    assert app.stored_value is None

def test_integration_divide_by_zero_error_handling():
    app = CalculatorApp()
    app.input_digit("5")
    app.set_operator("/")
    app.input_digit("0")
    app.calculate()
    assert app.display == "Error"