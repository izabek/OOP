# # Зачем нужно ООП?
# # Повторное использование кода (DRY): 
# # Создав класс один раз, можно создавать тысячи объектов.
# # Структурированность: Код становится понятнее, объекты «знают» свои данные и методы.
# # Удобство поддержки: Легко изменять логику конкретного объекта, не ломая всю программу.

# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
    
#     def drive(self):
#         print(f'{self.color}{self.brand} едит')
        
        
        
# class ElectroCar(Car):
#     def __init__(self, brand, color, battery):
#         self.brand = brand
#         self.color = color
#         self.battery = battery
        
#     def charge(self):
#         print(f'{self.brand} заряжается')
    
# car1 = ElectroCar("Tesla", "Белая", "100kwh")
# car1.drive()   
# car1.charge         


# class Truck(Car):
#     def __init__(self, brand, color, max_load):
#         self.brand = brand
#         self.color = color 
#         self.max_load = max_load
        
#     def load_cargo(self):
#         print(f'{self.max_load} Грузовик X Тонн')
    
# car1 = Truck("Truck", "черный" , "Тонна 200")
# car1.load_cargo()
# car1.drive() 


class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    
    
    def make_sound(self):
        print(f'{self.color}{self.name}издает звук')
    
    
class Dog(Animal):
    def __init__(self, name, color, breed):
        self.breed = breed
        self.color = color
        self.name = name
    
    def run(self):
        print(f'{self.name}бежит')
        
        
class Cat(Animal):
    def sleep(self):
        print(f'{self.name}спит')



dog1 = Dog("Шарик", "Черный", "Овчарка")
dog1.make_sound()
dog1.run()
cat1 = Cat("белый", "Красный")
cat1.sleep()