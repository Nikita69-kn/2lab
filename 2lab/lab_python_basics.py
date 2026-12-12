# Лабораторна робота: Основи Python
import sys
from random import randint

print("\n=== i. Типи даних ===")
a = "мій рядок"
a1 = 'N'
b = 5
b1 = 2.5
c = [1, 2, "три"]                 # list
d = {"name": "Нікіта", "num": b}  # dict
e = (10, 20)                      # tuple
f = {1, 2, 2, 3}                  # set
for value in [a, a1, b, b1, c, d, e, f]:
    print(value, "->", type(value).__name__)

print("\n=== ii. Константи та зарезервовані слова ===")
print("Константа 1:", True)
print("Константа 2:", None)
print(f"Вивід через f-рядок: {False}")
print("Версія Python:", sys.version.split()[0])
help("keywords")

print("\n=== iii. Вбудовані функції ===")
print("abs:", abs(-7.5))
print("len:", len("Nikita"), "| max:", max([4, 8, 2]), "| sum:", sum([1, 2, 3, 4, 5]))
print("round:", round(9.8765, 2), "| sorted:", sorted([7, 3, 9, 1]))

print("\n=== iv. Цикли ===")
subjects = ["математика", "фізика", "інформатика"]
for i in range(len(subjects)):
    print(f"Під номером {i} стоїть {subjects[i]}")
else:
    print("Цикл for пройшов повністю, без break")

count = 3
while count > 0:
    print("while: ще", count)
    count -= 1

print("\n=== v. Розгалуження ===")
A = randint(0, 1)
print(f"A = {A}, це правда" if A else "A = {}, це неправда".format(A))

mark = 82
if mark >= 90:
    print("Результат: відмінно")
elif mark >= 70:
    print("Результат: добре")
else:
    print("Результат: треба ще повчити")

print("\n=== vi. try -> except -> finally ===")
try:
    print(10 / 0)
except ZeroDivisionError as err:
    print("На нуль ділити не можна >", err)
finally:
    print("finally спрацьовує завжди")

try:
    int("привіт")
except ValueError as err:
    print("Це не число >", err)

print("\n=== vii. Контекстний менеджер with ===")
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Один\nДва\nТри\n")

with open("notes.txt", "r", encoding="utf-8") as file:
    for num, line in enumerate(file):
        print(f"{num}) {line.strip()}")

print("\n=== viii. Лямбда-функції ===")
def double(x):
    return x * 2

double_l = lambda x: x * 2
print("Звичайна функція:", double(6), "| лямбда:", double_l(6))

students = [("Андрій", 19), ("Нікіта", 18), ("Софія", 20)]
print("Сортування за віком:", sorted(students, key=lambda s: s[1]))

hello = lambda name, age: f"Мене звати {name}, мені {age} років"
print(hello("Нікіта", 18))
