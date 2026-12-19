# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 2, Q2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b
    if op == "pow": return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)
    if op in ("sin", "cos", "tan"):
        return getattr(math, op)(math.radians(a))
    raise ValueError("Unknown operation")

while True:
    op = input("\nOperation (+ - * / pow sqrt log sin cos tan history exit): ").strip()
    if op == "exit":
        break
    if op == "history":
        print(history)
        continue
    status = "FAILED"
    try:
        a = float(input("First number: "))
        b = float(input("Second number: ")) if op in ("+", "-", "*", "/", "pow") else None
        result = calculate(op, a, b)
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except OverflowError:
        print("Result too large")
    except NegativeSqrtError as e:
        print(e)
    except ValueError as e:
        print("Value error:", e)
    else:
        print("Result:", result)
        history.append({"op": op, "a": a, "b": b, "result": result})
        status = "OK"
    finally:
        print("Audit:", status, "| valid calculations:", len(history))
