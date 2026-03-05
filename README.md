# Quick-Calc

## Project Description
Quick-Calc is a basic calculator application designed to perform essential mathematical operations: addition, subtraction, multiplication, and division. It features a straightforward internal interface to chain calculations, handle floating-point logic, and gracefully manage edge cases like division by zero. The primary focus of this project is demonstrating robust software engineering practices through multi-layered testing and version control.

## Setup Instructions
1. Ensure you have Python 3.8+ installed on your system.
2. Clone this repository to your local machine.
3. (Optional but recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Run Tests
The test suite is built using `pytest`. To run all unit and integration tests with a single command, simply execute:
```bash
pytest
```
To see a more detailed, verbose output, you can run:
```bash
pytest -v
```

## Testing Framework Research

In the Python ecosystem, two of the most prominent testing frameworks are **Pytest** and the built-in **Unittest**. 

**Unittest** is included in the standard Python library, which means it requires no external dependencies. It follows an object-oriented approach inspired by Java's JUnit, requiring tests to be grouped into classes that inherit from `unittest.TestCase`. This provides a structured, predictable layout. However, it requires a lot of boilerplate code (e.g., `self.assertEqual()`, `self.assertRaises()`), making the tests somewhat verbose and sometimes harder to read for beginners.

**Pytest**, on the other hand, is a third-party framework that embraces Python's natural, functional style. It allows writing tests as simple functions and using the standard `assert` keyword, which significantly reduces boilerplate. Pytest also offers powerful features like fixtures for modular setup/teardown logic, parameterized testing, and excellent output reporting when a test fails. The main downside is that it adds an external dependency to the project.

**Final Choice:** For this project, **Pytest** was chosen over Unittest. The reduction in boilerplate makes the tests much easier to read and maintain, while its advanced exception testing (e.g., `pytest.raises`) simplifies testing edge cases like division by zero. Overall, Pytest provides a more modern and developer-friendly testing experience.