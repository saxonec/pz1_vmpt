print("--- Завдання 1: Виведення чисел від 1 до 10 ---")

for i in range(1, 11):
    print(i)


print("\n--- Завдання 2: Середнє значення трьох чисел ---")

num1 = float(input("Введіть перше число: "))
num2 = float(input("Введіть друге число: "))
num3 = float(input("Введіть третє число: "))
average = (num1 + num2 + num3) / 3
print(f"Середнє значення: {average}")


print("\n--- Завдання 3: Обчислення віку ---")

import datetime
current_year = datetime.datetime.now().year
birth_year = int(input("Введіть ваш рік народження: "))
age = current_year - birth_year
print(f"Вам {age} років.")


print("\n--- Завдання 4: Клас 'Книга' ---")

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        print(f"Назва: '{self.title}'")
        print(f"Автор: {self.author}")
        print(f"Рік видання: {self.year}")

my_book = Book(title="Кобзар", author="Тарас Шевченко", year=1840)
my_book.display_info()