num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

operator = input("Enter operator: ")

match operator:
    case "+":
        print("Addition:", num1 + num2)
    case "-":
        print("Subtraction:", num1 - num2)
    case "*":
        print("Multiplication:", num1 * num2)
    case "/":
        if num2 != 0:
            print("Division:", num1 / num2)
        else:
            print("Error: Division by zero is not allowed.")
    case "%":
        print("Modulus:", num1 % num2)
    case "**":
        print("Exponentiation:", num1 ** num2)
    case "//":
        if num2 != 0:
            print("Floor Division:", num1 // num2)
        else:
            print("Error: Division by zero is not allowed.")
    case _:
        print("enter a valid operator")