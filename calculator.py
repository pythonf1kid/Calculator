import math
while True:
    try:
        a = float(input("введите первое число: "))
    except ValueError:
        print("Введи число")
        continue

    op = input("Введите операцию (+, -, *, /): ")
    
    try:
        b = float(input("Введите второе число: "))
    except ValueError:
        print("Введи число")
        continue

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Нельзя")
            continue
        result = a / b
    else:
        print ("Неизвестнось")
        continue

    print(f"Результат: {result}")

    again = input("посчитать ещё? (да/нет)")
    if again.lower() != "да":
        break   