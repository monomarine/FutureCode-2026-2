"""
Создайте класс Person, у которого два метода:
greet() — печатает: ""Привет!""
say_bye() — печатает: ""Пока!""
Создайте несколько объектов этого класса и вызовите у каждого метод greet().
"""

class Person:
    def say_greet(self, name):
        print(f"Привет! меня зовут {name}!")
    def say_bye(self):
        print("Пока!")

persons = [Person(), Person(), Person()]

persons[0].say_greet('Alice')
persons[1].say_greet('Bob')
persons[2].say_greet('Jim')