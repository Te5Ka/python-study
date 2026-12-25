contacts = {}
stopped = False

while True:
    choice = input(f" 1 - добавить контакт \n 2 - найти номер по имени \n 3 - удалить контакт \n 4 - показать все контакты \n 0 - выход  \n Выбор: ")
    if choice == "1":
        while True:
            name = input("Введите имя контакта: ")
            if name == "":
                print("Отмена операции")
                stopped = True
                break # если без брика, то просто условие в вайл stopped == True
            else:
                stopped = False
                
            if name not in contacts:
                break
            else:
                print("Это имя уже занято!")

        if stopped == False:
            number = input("Введите номер контакта: ")
            contacts[name] = number
        
    elif choice == "2":
        find = input("Введите имя контакта: ")
        if find in contacts:
            print(f"Имя: '{find}', номер: '{contacts[find]}'")
        else:
            print("Такого имени нет!")

    elif choice == "3":
        find = input("Введите имя контакта: ")
        if find in contacts:
            print(f"Найден контакт - Имя: '{find}', номер: '{contacts[find]}'\n Начинаем удаления...")
            del contacts[find]
            print("Пух!")
        else:
            print("Такого имени нет!")
            
    elif choice == "4":
        if len(contacts) > 0:
            for name, number in contacts.items():
                print(f"Имя: '{name}', номер: '{number}'")
        else:
            print("Книга пуста!")
    elif choice == "0":
        print("Конец")
        break
    else:
        print("Нет такого пункта")