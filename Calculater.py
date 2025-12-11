import os
while True :
    num1 = int(input("type first number : "))
    operator = input("type operator : (* / - / + / +)")
    num2 = int(input("type second number : "))

    match operator:
        case "+":
            os.system("cls")
            print(num1 + num2)
        case "-":
            os.system("cls")
            print(num1 - num2)
        case "*":
            os.system("cls")
            print(num1 * num2)
        case "/":
            os.system("cls")
            print(num1 / num2)