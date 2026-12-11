"""
Нужно создать класс банковского счета.
Баланс должен меняться только через
операции внесения и снятия денег.
"""

class BankAccount:
    def __init__(self):
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, new_value : int):
        if new_value <= 0:
            print('невозможно установить отрицательный баланс')
        else:
            self.__balance = new_value
            print('деньги зачислены на счет')

b1 = BankAccount()
b1.balance = 10000
print(b1.balance)