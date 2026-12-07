"""
Создайте класс Button с методом click(),
который печатает: "Кнопка нажата!"

Создайте три разных кнопки и вызовите click()
у каждой, чтобы показать, что методы
работают независимо для каждого объекта.
"""
from itertools import count


class Button:
    def __init__(self, count):
        self.count = 0
    def click(self):
        self.count += 1
        print(f"кнопка нажата {self.count} раз")

but1 = Button(0)
but2 = Button(0)

for i in range(10):
    but1.click()

print()
for i in range(3):
    but2.click()