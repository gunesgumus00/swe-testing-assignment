# Testing Strategy and Documentation

## Testing Strategy
Our testing strategy for Quick-Calc aims to ensure absolute reliability of the core mathematical operations and seamless interaction between the user input state and the underlying logic. 

**What we tested:**
- The core math functions (`add`, `subtract`, `multiply`, `divide`) as isolated units.
- Edge cases including negative numbers, decimals, large numbers, and division by zero exceptions.
- The integration flow in the `CalculatorApp`, simulating a user typing numbers, picking an operator, and computing a result.
- The correct reset of the application state when the "Clear" (C) function is triggered.

**What we did not test:**
- Graphical User Interface (GUI): Since this project relies on a logical mock class (`CalculatorApp`) simulating user keystrokes without an actual graphical layer (like Tkinter or PyQt), we did not test visual components.
- Performance testing: The simple operations take negligible time, so load/performance testing was deemed out of scope.

## Lecture Concepts Applied

### 1. The Testing Pyramid
The Testing Pyramid suggests that a healthy test suite should have a large base of fast, isolated Unit Tests and a smaller top layer of slower, broader tests (Integration, UI). Our project reflects this accurately: we have a broader foundation of **8 Unit Tests** validating individual mathematical functions, supported by a smaller set of **3 Integration Tests** verifying that these functions work together correctly when driven by the app's state machine.

### 2. Black-box vs White-box Testing
- For our **Unit Tests**, we primarily used **White-box testing**. By knowing the internal implementation (e.g., that `divide()` explicitly raises a `ValueError`), we specifically wrote tests to trigger these internal branches (`pytest.raises`).
- For our **Integration Tests**, we used a **Black-box testing** approach. We simulate inputs to the `CalculatorApp` (`input_digit()`, `set_operator()`) and only assert the visible output (`app.display`). We do not check internal variables during the calculation phase, treating the app as a cohesive black box.

### 3. Functional vs Non-Functional Testing
All our tests currently fall under the category of **Functional Testing**. We verify that the software behaves exactly according to the requirements (e.g., addition works, clear resets to zero). We intentionally excluded **Non-Functional Testing** (such as scalability, performance, or security testing) because a basic calculator does not exhibit complex non-functional requirements that justify the extra testing overhead.

## Test Results Summary

| Test Name | Type | Pass/Fail Status |
|-----------|------|------------------|
| `test_add_positive_numbers` | Unit | Pass |
| `test_add_negative_numbers` | Unit | Pass |
| `test_subtract_numbers` | Unit | Pass |
| `test_subtract_large_numbers` | Unit | Pass |
| `test_multiply_numbers` | Unit | Pass |
| `test_multiply_decimal_numbers` | Unit | Pass |
| `test_divide_numbers` | Unit | Pass |
| `test_divide_by_zero` | Unit | Pass |
| `test_integration_addition_flow` | Integration | Pass |
| `test_integration_clear_functionality` | Integration | Pass |
| `test_integration_divide_by_zero_error_handling` | Integration | Pass |