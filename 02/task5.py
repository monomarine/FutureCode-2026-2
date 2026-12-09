"""
Создайте класс Button с методом click(),
который печатает: "Кнопка нажата!"

Создайте три разных кнопки и вызовите click()
у каждой, чтобы показать, что методы
работают независимо для каждого объекта.
"""

class Button:
    def __init__(self, text):
        self.text = text

    def click(self):
        print(f"нажата кнопка {self.text}")

butt1 = Button("сохранить")
butt2 = Button("выйти")
butt3 = Button("открыть")

butt1.click()
butt2.click()
butt3.click()
