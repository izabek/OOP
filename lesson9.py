# Инкапсуляция в ООП 
# 📌 Что такое инкапсуляция

# Инкапсуляция — это принцип ООП, при котором:

# данные внутри объекта скрываются, и доступ к ним происходит только через специальные методы.


# Основные уровни доступа в Python

# 1. Открытый (public)
# self.name
# доступен всем

# 2. Защищённый (protected)
# self._name

# 3. Приватный (private)
# self.__name

# скрыт внутри класса

# Основные уровни доступа в Python

# 1. Открытый (public)
# self.name
# доступен всем

# 2. Защищённый (protected)
# self._name

# 3. Приватный (private)
# self.__name

# скрыт внутри класса
# Итог урока

# ✔ Инкапсуляция = скрытие данных + контроль доступа
# ✔ Используем __ для защиты
# ✔ Работаем через методы
# ✔ Это защита от неправильного использования


# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
        
#     def get_age(self):
#         return self.__age
    
#     def set_age(self, age):
#         if age > 0:
#             self.__age = age
#         else:
#             print("Возраст не может быть отрицательным")
            
# user = User("Ali", 20)

# print(user.get_age())

# user.set_age(-10)

# print(user.get_age())


# class  BankAccount:
#     def __init__(self,owner, balance):
#         self.owner = owner
#         self.balance = balance
        
        
#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
            
#     def withdraw(self, amount):
#         if 0 < amount <= self.balance:
#             self.balance -= amount
#         else:
#             print("недосточно средств или не верно сумма!")

#     def get_balance(self):
#         return self.balance
    
# acc = BankAccount("Иван", 1000)

# acc.balance = +501

# print(acc.get_balance())


class  BankAccount:
    def __init__(self,owner, balance):
        self.owner = owner
        self.__balance = balance
        
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("недосточно средств или не верно сумма!")

    def get_balance(self):
        return self.__balance
    
acc = BankAccount("Иван", 1000)

acc.__balance = 1000000000000000

print(acc.get_balance())