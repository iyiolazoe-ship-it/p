def add(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def times(a, b):
    return a * b


def division(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b  


def calculator():
    try:
        num1 = float(input("First number: "))
        num2 = float(input("Second number: "))
        choice = input("Choose +, -, *, /: ")

        if choice == "+":
            print("Result:", add(num1, num2))
        elif choice == "-":
            print("Result:", subtraction(num1, num2))
        elif choice == "*":
            print("Result:", times(num1, num2))
        elif choice == "/":
            print("Result:", division(num1, num2))
        else:
            print("Invalid operator selected.")

    except ValueError:
        print("Error: Please enter valid numbers.")
    except ZeroDivisionError as e:
        print("Error:", e)

calculator()
