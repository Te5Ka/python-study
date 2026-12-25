import json
import os

def show_all(contacts):
    if len(contacts) > 0:
        for name, number in contacts.items():
            print(f"Имя: '{name}', номер: '{number}'")
    else:
        print("Книга пуста!")

def find_contact(contacts, name=None):
    if name is None:
        name = ask_name()
    if name in contacts:
        return name
    else:
        return None

def delete_contact(contacts):
    name = find_contact(contacts)
    if name in contacts:
        print(f"Найден контакт - Имя: '{name}', номер: '{contacts[name]}'\n Начинаем удаления...")
        del contacts[name]
        print("Пух!")
    else:
        print("Такого имени нет!")

def ask_name():
    name = input("Введите имя контакта (Для отмемы, оставьте поле пустым): ")
    if name == "" or name == " ":
        return False
    else:
        return name

def ask_number():
    number = input("Введите номер контакта: ")
    return number
        
def add_contact(contacts, name=None, number=None):
    if name is None:
        name = ask_name()
    if name is False:
                print("Отмена операции")
                return

    while name in contacts:
        print("Это имя уже занято!")
        name = ask_name()
        if name is False:
            print("Отмена операции")
            return

    if number is None:
        number = ask_number()
    contacts[name] = number


def save_contacts(contacts):
    with open("contacts.json", "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False, indent=4)

def load_contacts():
    with open("contacts.json", "r", encoding="utf-8") as f:
        contacts = json.load(f)
        return contacts

try:
    contacts = load_contacts()
except FileNotFoundError:
    print("Файл не було знайдено, створюемо пустий список")
    contacts = {}
except json.JSONDecodeError:
    os.replace("contacts.json", "contacts_broken.json")
    print("Файл пошкоджено, ім'я було змінено на contacts_broken.json")
    print("Створюємо новий файл")
    contacts = {}

while True:
    choice = input(f" 1 - добавить контакт \n 2 - найти номер по имени \n 3 - удалить контакт \n 4 - показать все контакты \n 0 - выход  \n Выбор: ")
    if choice == "1":
        add_contact(contacts)
        save_contacts(contacts)
        
    elif choice == "2":
        name = find_contact(contacts)
        if name != None:
            print(f"Имя: '{name}', номер: '{contacts[name]}'")
        else:
            print("Такого имени нет!")

    elif choice == "3":
        delete_contact(contacts)
        save_contacts(contacts)
            
    elif choice == "4":
        show_all(contacts)  
    elif choice == "0":
        save_contacts(contacts)
        print("Конец")
        break
    else:
        print("Нет такого пункта")