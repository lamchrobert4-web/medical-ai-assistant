COMMAND = "calc"
DESCRIPTION = "Simple calculator"
VERSION = "1.0"

def run(args=None):
    expr = input("Expression: ")

    try:
        result = eval(expr)
        print("=", result)
    except Exception as e:
        print("Error:", e)
