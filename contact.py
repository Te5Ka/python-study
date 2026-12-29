class Contact:
    def __init__(self, name, number):
        self.name = name
        self.number = number

    def change_number(self, new_number):
        self.number = new_number

    def info(self):
        return (f"{self.name}: {self.number}")

boris = Contact("Boris", "12345678")
b = Contact("B", "007")

print(boris.info())
print(b.info())

boris.change_number("87654321")

print(boris.info())
print(b.info())