# Полиморфизм в Python — это когда один и тот же метод 
# или действие работает по-разному для разных объектов.
# Полиморфизм — это способность разных объектов
# иметь одинаковые методы,
# но выполнять их по-разному.


# print(len("hello"))  
# print(len([1, 2, 3]))



# class Dog:
#     def sound(self):
#         print("Гав")

# class Cat:
#     def sound(self):
#         print("Мяу")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()


#Абстракция это когда дочерние классы обьязаны
#использовать абрактный метод Отцовского класса
декаратыр
# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


#     def eat(self):
#         pass


# class Dog(Animal):
#     def sound(self):
#         print("Гав")

#     def eat(self):
#         print("Эт")


# class Cat(Animal):
#     def sound(self):
#         print("Мяу")

#     def eat(self):
#         print("Корм")


# animals = [Dog(), Cat()]


# for animal in animals:
#     animal.sound()
#     animal.eat()


# class Payler:
#     def pay(self):
#         print("Оплата через Payler")

# class OBank:
#     def pay(self):
#         print("Оплата через OBank")

# class MBank:
#     def pay(self):
#         print("Оплата через MBank")


# payments = [Payler(), OBank(), MBank()]

# for payment in payments:
#     payment.pay()
    
    
# from abc import ABC, abstractmethod

# class Transport(ABC):
    
#     @abstractmethod
#     def move(self):
#         pass 
    
# class Car(Transport):
#     def move(self):
#         print("Едет по дороге")
        
# class Plane(Transport):
#     def move(self):
#         print("Летит в небе")
        
# class Boat(Transport):
#     def move(self):
#         print("Плывет по воде")
        
# bol = [Car(), Plane(), Boat()]

# for transport in bol:
#     transport.move()


# from abc import ABC, abstractmethod

# class Payment(ABC):
    
#     @abstractmethod
#     def  pay(self, amount):
#         pass
    
# class CardPayment(Payment):
#     def pay(self, amount):
#         print(f'Оплата картой:{amount}')
    
# class CashPayment(Payment):
#     def pay(self, amount):
#         print(f"Оплата наличными:{amount}")
        
# class CryptoPayment(Payment):
#     def pay(self, amount):
#         print(f"Оплата криптой:{amount}")
        
# ass = [CardPayment(), CashPayment(), CryptoPayment() ]

# for payment in ass:
#     payment.pay(1000)


# from abc import ABC, abstractmethod

# class Delivery(ABC):
    
#     @abstractmethod
#     def deliver(self, order_id):
#         pass
    
# class BikeCourier(Delivery):
#     def deliver(self, order_id):
#         print(f"Доставка на велосипеде заказа #123{order_id}")
        
# class CarCourier(Delivery):
#     def deliver(self, order_id):
#         print(f"Доставка на машине заказа #123{order_id}")
        
# class  DroneCourier(Delivery):
#     def deliver(self, order_id):
#         print(f'Доставка дроном заказа #123{order_id}')
        
# naim = [BikeCourier(), CarCourier(), DroneCourier()]

# for delivery in naim:
#     delivery.deliver(123)