"""
Создайте класс Door с методами:
open() — вызывает squeak(),
затем печатает "Дверь открыта"
squeak() — печатает "*скрип*"
"""

class Door:
    def squeak(self):
        print("*скрип*")

    def open(self):
        self.squeak()
        print("Дверь открыта")

door = Door()
door.open()