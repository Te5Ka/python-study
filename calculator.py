num1 = float(input("Введите первое число: "))
operator = input("Введите знак (+ - * /)")
num2 = float(input("Введите второе число: "))

if operator == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
    
elif operator == "-":
    print(f"{num1} - {num2} = {num1 - num2}")

elif operator == "*":
    print(f"{num1} * {num2} = {num1 * num2}")

elif operator == "/":
    if num2 != 0:
        print(f"{num1} / {num2} = {num1 / num2}")
    else:
        print("Ошибка: Деление на 0")

else:
    print("Ошибка: Неизвестный оператор")