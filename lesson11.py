#  Задача 6:
     
# from abc import ABC, abstractmethod


# class Ride(ABC):
    
#     @abstractmethod
#     def calculate_price(self, distance):
#         pass
    
#     @abstractmethod
#     def start_ride(self):
#         pass
    
# class EconomyRide(Ride):
#     def calculate_price(self, distance):
#         return self, distance
#     def start_ride(self):
#         print("economy → 5 сом / km")
        
# class ComfortRide(Ride):
#     def calculate_price(self, distance):
#         return self,distance
    
#     def start_ride(self):
#         print("comfort → 10 сом / km")
        
# class BusinessRide(Ride):
#     def calculate_price(self, distance):
#         return self, distance
    
#     def start_ride(self):
#         print("business → 20 сом / km")
        
# goo = [EconomyRide(), ComfortRide(), BusinessRide()]

# for ride in goo:
#     ride.calculate_price(100)
#     ride.start_ride()
    
# Задания 5
from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass
    
class EmailNotifier(Notifier):
     def send(self, message):
         print(f'"Gmail смс"{message}')
         
class SMSNotifier(Notifier):
     def send(self, message):
         print(f'Sms-сообщени {message}')
         
class TelegramNotifier(Notifier):
     def send(self,message):
        print(f'Ватсапный смс{message}')
        
ass = [EmailNotifier(), SMSNotifier(), TelegramNotifier()]

for Notifier in ass:
    Notifier.send(+999)
        
        