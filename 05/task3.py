"""
В игре есть разные типы бойцов (Воин, Маг).
Нужно написать функцию,
которая отдает команду атаковать.
"""

class Mage:
    def __init__(self, name):
        self.name = name

    def attack(self):
        print(f"маг {self.name} кастует заклинание")

class Warrior:
    def __init__(self, name):
        self.name = name

    def attack(self):
        print(f"воин {self.name} атакует мечом")

m = Mage('Bob')
w = Warrior('Rick')

m.attack()
w.attack()