"""
Создайте класс Person, у которого два метода:
greet() — печатает: ""Привет!""
say_bye() — печатает: ""Пока!""
Создайте несколько объектов этого класса и вызовите у каждого метод greet().
"""


class Person:
    def greet(self):
        print('Привет!')
    def say_bye(self):
        print('Пока!')


persons = []
for i in range(5):
    p = Person()
    persons.append(p)

for p in persons:
    p.greet()
    p.say_bye()