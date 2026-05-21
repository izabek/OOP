# Тема ООП
# ООП (Обьектно - Оринетированное Программирование) в Python - это способ организации код,
# при котором программа строится вокруг <<обьектов>>, а не функций.
# Обьект обьединяет в себе данные (характеристики) и действия (функции) над ними.


# Ключевые понятия:
# class: чертеж, <<форма для печенья >> или шаблон.
# Например, класс Car описывает,  что у всех маши есть марка и цвет.

# Обьект: Это конкретное печенье, cозданное по форме.
# Например, красный Toyota - это обьект класса Car.

# Аргументы: Характеристики обьекта (цвет, скорость, имя).
# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
    
#     def drive(self):
#         print(f'{self.color}{self.brand}')
    
#     def fly(self):
#         print(f'{self.brand}{self.color}')
    
#     def stop(self):
#         print(f'{self.color}{self.brand} стоит дома')
        
# car1 = Car("Toyota", "Красная")
# car2 = Car("BMW","Черная")
# car3 = Car("Санжарбек","Решил математическую задачу")
# car4 = Car("airplane" , "Смешно")
    
# car1.drive()
# car2.stop()
# car4.fly()

# Медоды: Действия, которые обьект может выполнять (ехать, тормозить, подать сигнал.)

# class BankAccount:
#     def __init__(self, Goal, passa):
#         self.Goal = Goal
#         self.passa = passa
    
#     def animal(self):
#         print(f'{self.Goal}{self.passa}')
#     def bank(self):
#         print(f'{self.Goal}{self.passa}')
#     def student(self):
#         print(f'{self.Goal}{self.passa}')
#     def moon(self):
#         print(f'{self.Goal}{self.passa}')
# ac1 = BankAccount("spring","весна")      
# ac2 = BankAccount("summer","лето")
# ac3 = BankAccount("autumn","осень")
# ac4 = BankAccount("winter","зима")
       
# ac1.animal()
# ac2.bank()
# ac3.student()
# ac4.moon()

# class Mbank:
#     def __init__(self, balance):
#         self.balance = balance
        
#     def balance_nurs(self, amount):
#             print("Баланс Нурсултан:", amount)

#     def deposit(self):
#         nursultan = int(input("Нурсултан напиши деньги которые хочешь отправить к Изабек байке:"))
#         a = self.balance + nursultan
#         print("Ваше баланс:", a)
      
# izabek = Mbank(balance=1000) 
# nurs = Mbank(balance=1000)
# izabek.deposit()
# nurs.balance_nurs(amount=500)

# class Mbank:
#     def __init__(self, balance, nurs_amount):
#         self.balance = balance
#         self.nurs_amount = nurs_amount
#     def deposit(self):
#         a = self.balance + self.nurs_amount
#         b = self.nurs_amount - self.nurs_amount
#         print("Ваше баланс:", a)
#         print("Баланс Нурсултана:", b)
#     def withdraw(self):
#         g = self.nurs_amount - 500
#         f = self.nurs_amount - g
#         print("Баланс Нурсултана", f)
# izabek = Mbank(balance=1000, nurs_amount=1000) 
# izabek.deposit()
# izabek.withdraw()


# class Obank:
#     def __init__(self, balance, sanjar):
#         self.balance = balance
#         self.sanjar = sanjar
        
#     def deposit(self, amount):
#         a = self.amount = amount
#         b = self.balance + amount
#         print("Ваше баланс:" , a)
#         print("Санжарбек:" , b)
        
#     def withdraw(self):    
#         c = self.sanjar = 1500
#         d = self.sanjar - c
#         print("Баланс Санжарбек", d)
        
        
# san = Obank(balance=2000, sanjar=2000)
# san.deposit(2000)
# san.withdraw()

# class Mbank:
#     def __init__(self, balance, nurs_amount, pin, phone):
#         self.balance = balance
#         self.nurs_amount = nurs_amount
#         self.pin = pin
#         self.phone = phone
        
#     def deposit(self):
#         if self.pin != 1748:
#             print("Ваш пинкод неправильный")
#         else:
#             a = self.balance + self.nurs_amount
#             b = self.nurs_amount - self.nurs_amount
#             print("Ваш баланс:", a)
#             print("Баланс Нурсултана:", b)

#     def withdraw(self):
#         if self.pin != 1748:
#             print("Ваш пинкод неправильный")
#         elif self.phone != 557541222:
#             print("Ваш номер телефона не совпадает")
#         else:
#             g = self.nurs_amount - 500
#             f = self.nurs_amount - g
#             print("Баланс Нурсултана:", f)

# izabek = Mbank(balance=1000, nurs_amount=1000, pin=1748, phone=557541222)
# izabek.deposit()
# izabek.withdraw()


class Mbank:
    def __init__(self, balance, nurs_amount, pin, login):
        self.balance = balance
        self.nurs_amount = nurs_amount
        self.pin = pin
        self.login = login
        
        
    def login_mbank(self):
        if self.pin != 8747:
            print("Ваше пин код не правильный")
            return False
        elif self.login != "Sanjarbek":
            print("Ваш пин неправильнный")
            return False
        else:
            return True
        
    def deposit(self):    
        a = self.balance + self.nurs_amount
        b = self.nurs_amount - self.nurs_amount
        print("Ваш баланс:", a)
        print("Баланс Нурсултана:", b)


    def withdraw(self):
        g = self.nurs_amount - 500
        f = self.nurs_amount - g
        print("Баланс Нурсултана:", f)




def transfer():
    a = Mbank(balance=1000, nurs_amount=1000, pin=8747, login="sanjarbek")
    if a.login_mbank:
        izabek = Mbank(balance=1000, nurs_amount=1000, pin=8747, login="sanjarbek")
        izabek.deposit()
    elif a.login_mbank:
        print("Ваше логин")
        izabek.withdraw()
    else:
        print("Что то пошло не так")
        
        
transfer()



