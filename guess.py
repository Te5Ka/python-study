import random
dice = random.randint(1, 100) # рандомізатор
n = 0                         # кількість спроб
your_num = -1
#print(dice)
while dice != your_num:
    your_num = int(input("Введите своё число: "))
    n+=1
    if your_num < dice:
        print("Больше")
    elif your_num > dice:
        print("Меньше")
    else:
        print(f"Угадал, потребовалось {n} попыток")