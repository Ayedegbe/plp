f_number = int(input("Enter a number: "))
s_number = int(input("Enter a number: "))
operation = input("Enter a operation (+, -, *, /: ")

def addition(a, b):
    return a + b
def subtraction(a, b):
    return a - b
def multiplication(a, b):
    return a * b
def division(a, b):
    return a / b

if operation == "+":
    print(addition(f_number, s_number))
elif operation == "-":
    print(subtraction(f_number, s_number))
elif operation == "*":
    print(multiplication(f_number, s_number))
elif operation == "/":
    print(division(f_number, s_number))
