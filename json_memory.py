import json
import os

def save(data):
    with open("test.json", "w", encoding="utf-8") as f:
        json.dump(data, f)

def load():
    try:
        with open("test.json", "r", encoding="utf-8") as f:
            test = json.load(f)
    except FileNotFoundError:
        print("Файл не знайдено, створюємо новий.")
        test = {}
    except json.JSONDecodeError:
        print("Файл пошкоджено, його було перейменовано в test_broken.json (Для відновлення виправіть його вручну)")
        os.replace("test.json", "test_broken.json")
        test = {}        
    return test

test = {"123": "qwer"}
print(test)
test = load()
print(test)
save(test)
print(test)