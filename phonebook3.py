import json
import os

def ask_name():
    name = input("Вкажіть ім'я контакту (Для відмови залиште поле порожнім): ")
    return False if name == "" or name == " " else name

def ask_number():
    number = input("Вкажіть номер контакту (Для відмови залиште поле порожнім): ")
    return False if number == "" or number == " " else number

def add_contact(contacts):
    name = ask_name()
    if name is False:
        return False
    result = find_contact(contacts, name)

    while result in contacts:
        if result is not None:
            name = ask_name()
            if name is False:
                return False
            result = find_contact(contacts, name)

    number = ask_number()
    if number is False:
        return False
    else:
        contacts[name] = number
        save_json(contacts)
        
def find_contact(contacts, name=None):
    find = ask_name() if name is None else name
    if find is False:
        return False

    return find if find in contacts else None

def delete_contact(contacts):
    name = find_contact(contacts)
    if name is False:
        return False
    elif name is None:
        return None
    else:
        del contacts[name]
        save_json(contacts)
        return name

def show_all(contacts):
    for name, number in contacts.items():
        print(f"{"=" * 20}\n Ім'я: {name}\n Номер телефону: {number} \n{"=" * 20}")

def save_json(contacts):
    with open("contacts.json", "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=4)

def load_json():
    with open("contacts.json", "r", encoding="utf-8") as f:
        contacts = json.load(f)
        return contacts

try:
    contacts = load_json()
except FileNotFoundError:
    print("Файл не було знайдено, створюемо пустий список")
    contacts = {}
except json.JSONDecodeError:
    os.replace("contacts.json", "contacts_broken.json")
    print("Файл пошкоджено, ім'я було змінено на contacts_broken.json для ручного відновлення")
    print("Створюємо новий файл")
    contacts = {}

while True:

    match input(" 1 - Додати контакт \n 2 - Знайти номер за іменем \n 3 - Видалити контант \n 4 - Переглянути весь список \n 0 - Вийти з програми \n Введіть номер функції яку бажаєте виконати: "):
        case "1":
            status = add_contact(contacts)
            if status is False:
                print("Відміна операції") 
            else:
                print("Контакт додано.")


        case "2":
            status = find_contact(contacts)
            if status is False:
                print("Відміна операції") 
            elif status is None:
                print("Контакт не знайдено!")
            else:
                print(f"Ваш контакт:\n{"=" * 20}\n Ім'я: {status}\n Номер телефону: {contacts[status]} \n{"=" * 20}")

        case "3":
            status = delete_contact(contacts)
            if status is False:
                print("Відміна операції") 
            elif status is None:
                print("Контакт не знайдено!")
            else:
                print(f"Контакт {status} було видалено!")

        case "4":
            show_all(contacts)

        case "0":
            print("Вихід з програми. \n Зберігаю дані...")
            save_json(contacts)
            break

        case _:
            print("Невідома команда, спробуйте ще раз.")