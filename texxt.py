import math

class Calculator:

    def __init__(self):
        self.operations = {
            "+": lambda a,b: a + b,
            "-": lambda a,b: a - b,
            "*": lambda a,b: a * b,
            "/": lambda a,b: a / b
        }

    def add_operation(self, symbol, function):
        self.operations[symbol] = function

    def calculate(self, a, op, b=None):

        if not isinstance(a,(int,float)):
            raise TypeError("First value must be a number")

        if b is not None and not isinstance(b,(int,float)):
            raise TypeError("Second value must be a number")

        if op not in self.operations:
            raise ValueError("Invalid operation")

        return self.operations[op](a,b)


# advanced operations
def power(a,b):
    return a**b

def square_root(a,b=None):
    return math.sqrt(a)

def log(a,b=None):
    return math.log(a)


# main program
calc = Calculator()

calc.add_operation("^", power)
calc.add_operation("sqrt", square_root)
calc.add_operation("log", log)

while True:

    op = input("Operation (+ - * / ^ sqrt log) or exit: ")

    if op == "exit":
        break

    try:
        a = float(input("First number: "))

        if op in ["sqrt","log"]:
            result = calc.calculate(a,op)
        else:
            b = float(input("Second number: "))
            result = calc.calculate(a,op,b)

        print("Result:", result)

    except Exception as e:
        print("Error:", e)
