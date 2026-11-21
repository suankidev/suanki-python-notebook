
'''Add two numbers'''

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b


def multiply(a,b):
    return a * b


def divide(a,b):
    return a / b



def calculate(a,b, operation):
    match operation:
        case "add":  return a + b
        case "subtract": return a - b
        case "divide": return a / b
        case "multiply": return a * b
        case _: raise ValueError("Invalid operation type")



