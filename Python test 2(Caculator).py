def add(a , b):
    return a + b

def subtraction(a , b):
    return a - b

def times(a , b):
    return a * b

def devision(a , b):
    if b == 0:
        raise ZeroDivisionError("cannot divied zero")

def caculator():
    try:
        num1 = float(input("first number:"))
        num2 = float(input("second number:"))
        choice = input ("Choose +, -, * , /:")

        if choice == "+":
            print("Result:", add(num1 , num2))
        elif choice == "-":
        