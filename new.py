def greet():
    return "Hello from the new file!"


print(greet())

def divison(a, b):
    try:
        return a / b
    
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed"


print(divison(10, 0))

