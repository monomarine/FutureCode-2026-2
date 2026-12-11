"""
реализовать класс Triangle(a, b, c) с методом is_valid(),
проверяющим неравенство треугольника (сумма любых двух сторон строго больше третьей).
Считать три числа, вывести "YES" или "NO".
"""

class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def is_valid(self):
        if self.a + self.b > self.c or self.a + self.c > self.b or self.b + self.c > self.a:
            print("YES")
        else:
            print("NO")

a = int(input())
b = int(input())
c = int(input())

triangel = Triangle(a, b, c)
triangel.is_valid()