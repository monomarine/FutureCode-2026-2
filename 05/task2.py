"""
Пусть имеются классы Circle и Rectangle.
Нужно уметь посчитать площадь этих фигур.
"""
import math

class Circle:
    def __init__(self):
        self.__radius = 1

    @property
    def radius(self):
        return self.__radius

    @radius.setter
    def radius(self, r):
        if r <= 0:
            r = 1
            print('радиус не может быть меньше 0. установлено значение по умолчанию - 1')
        else:
            self.__radius = r

    def area(self):
        return math.pi * self.radius ** 2


c = Circle()
c.radius = -654
print(c.area())
