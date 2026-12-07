"""
Создайте класс Car, у которого есть два метода:
- start() — выводит: ""Машина завелась"".
- stop() — выводит: ""Машина остановилась"".
"""

class Car:
    def start(self):
        print("Машина завелась")
    def stop(self):
        print("Машина остановилась")

car1 = Car()
car1.start()
car1.stop()