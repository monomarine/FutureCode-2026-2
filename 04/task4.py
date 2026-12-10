"""
реализовать класс BankAccount (владелец, баланс)
с методами deposit, withdraw (возвращает "Снятие успешно"/"Недостаточно средств")
и show_balance ("Текущий баланс: {balance}").

Считать владельца, начальный баланс, число операций и сами операции (DEPOSIT/WITHDRAW сумма),
вывести результат каждой операции и итоговый баланс.
"""
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print("Снятие успешно")
        else:
            print("Недостаточно средств")

    def show_balance(self):
        print(f"Текущий баланс: {self.balance}")


owner_name = input()
initial_balance = int(input())
num_operations = int(input())

b = BankAccount(owner_name, initial_balance)
for i in range(num_operations):
    task = input().split()
    if task[0] == "deposit":
        b.deposit(int(task[1]))
    elif task[0] == "withdraw":
        b.withdraw(int(task[1]))

b.show_balance()