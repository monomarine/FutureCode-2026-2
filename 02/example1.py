class Computer:
    def __init__(self):
        self.is_working = True

    def turn_off(self):
        if self.is_working:
            self.is_working = False
            print('Компьютер выключен')
        else:
            print('Компьютер уже выключен')

    def turn_on(self):
        if self.is_working:
            print('Компьютер уже включен')
        else:
            self.is_working = True
            print('Компьютер включен')

com = Computer()
com.turn_on()
com.turn_off()