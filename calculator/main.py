# main.py

import sys
from pkg.calculator import Calculator
from pkg.render import render


def main():
    calculator = Calculator()
    if len(sys.argv) <= 1:
        print("Calculator App")
        print('Usage: python main.py "<expression>"')
        print('Example: python main.py "3 + 5"')
        return

    expression = " ".join(sys.argv[1:])
    new_expression = ""
    for i, char in enumerate(expression):
        if char in ['+', '-', '*', '/']:
            if i > 0 and expression[i-1] != ' ':
                new_expression += ' '
            new_expression += char
            if i < len(expression) - 1 and expression[i+1] != ' ':
                new_expression += ' '
        else:
            new_expression += char
    expression = " ".join(new_expression.split())

    try:
        result = calculator.evaluate(expression)
        to_print = render(expression, result)
        print(to_print)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
