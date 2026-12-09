"""
Создайте класс Car, у которого есть два метода:
- start() — выводит: ""Машина завелась"".
- stop() — выводит: ""Машина остановилась"".
"""
from jedi.debug import speed


class Car:
    def start(self):
        speed = 0
        print('автомобиль начал разгон')
        for i in range(10):
            speed = speed + 10
            print(f"скорость автомобиля - {speed} км/ч")

    def stop(self):
        speed  = 100
        print("автомобиль начинает торможение")
        for i in range(5):
            speed = speed - 20
            print(f"скорость автомобиля - {speed} км/ч")

car1  = Car()
car2 = Car()

car1.start()
car1.stop()