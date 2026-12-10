"""
Employee(name, salary, position)
с методом promote(new_position, salary_increase),
который обновляет должность, увеличивает зарплату
и возвращает строку
"Сотрудник {name} повышен до должности {new_position}, новая зарплата: {salary}."

 Считать 5 строк (имя, зарплата, должность, новая должность, прибавка),
 вывести результат promote().
"""

class Employee:
    def __init__(self, name, salary, position):
        self.name = name
        self.salary = salary
        self.position = position

    def promote(self, new_position, salary_increase):
        self.salary = self.salary + salary_increase
        self.position = new_position
        print(f"Сотрудник {self.name} "
              f"повышен до должности {self.position}, "
              f"новая зарплата: {self.salary}")

name = input()
zarp = int(input())
dolz = input()
ndol = input()
prib = int(input())

emp = Employee(name, zarp, prib)
emp.promote(ndol, prib)
















