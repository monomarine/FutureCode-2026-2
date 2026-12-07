"""
Создайте класс Door с методами:
open() — вызывает squeak(),
затем печатает "Дверь открыта"
squeak() — печатает "*скрип*"
"""

class Door:
    def squeak(self):
        print("*СКРИП*")
    def open(self):
        self.squeak()
        print("Дверь открыта")

d = Door()
d.open()
