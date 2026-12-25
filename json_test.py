import json

ages = {"Ivan": 20, "Olya": 22}

with open("ages.json", "w", encoding="utf-8") as f:
    json.dump(ages, f, ensure_ascii=False, indent=4)

with open("ages.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

print(loaded["Olya"])