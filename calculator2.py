operators = ["+", "-", "*", "/"]

while True:
    print("Что бы остановить напиши 'В' или 'в'")
    str1 = (input("Введите первое число: "))
    if str1 == "в" or str1 == "В":
        print("Пока!")
        break

    operator = input("Введите знак (+ - * /)")
    while operator not in operators:
         operator = input("Ошибка, такого оператора нет. Возможные(+ - * /): ")
    
    str2 = (input("Введите второе число: "))
    if str2 == "В" or str2 == "в":
        print("Пока!")
        break

    try:
        num1 = float(str1)
        num2 = float(str2)
    except ValueError:
        print("Невірний формат вводу! Спробуйте ще раз")
        continue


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