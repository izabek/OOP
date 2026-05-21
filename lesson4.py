# Новая тема - модули(библиотеки)
# "Модуль - это коробка с готовым кодом"
# Легкая тема

# 1. math

# import math

# print(math.sin(16))

# import random

# print(random.randint(1,550))

# import datetime

# print(datetime.datetime.now())

# from lesson4 import add
# add(5,3)

# 1.
# import math

# def matematic(a):
#     try:
#         with open("test.txt", 'w') as f:
#           f.write(f'{math.sqrt(a)}')  
#     except ValueError:   
#         print('Ошибка')
# matematic(14)
# 3

# import random

# def era(a):
#     try:
#         with open("test.txt", 'w') as f:
#             b = random.randint(100,300)
#             f.write(f'{b + a}, {b}')
#     except ValueError:
#         print("Ошибка")
# era(12)

# 5
# import datetime
# datetime.datetime.now()
# def i():
#     try:
#         with open("test.txt" , 'w') as f:
#             f.write(f'{datetime.datetime.now()}')
#     except ValueError:
#         print("Текущее время:")
# i()
# 6
# import datetime
# def log_message(text):
#     try:
#         with open("test.txt" , 'a') as f:
#             f.write(f'{(text)}:')
#     except ValueError:
#         print("Ошибка")
# a = datetime.datetime.now()        
# log_message(a)
# 7

# def save_number():
#     a = input("Введите число: ")
#     try:
#         b = float(a)
#         with open("numbers.txt", "a") as f:
#             f.write(f"{b}")
#     except ValueError:
#         print("Ошибка:")
# save_number()
# 8
# import math
# import datetime

# def log_message(text):
#     try:
#         with open('test.txt', 'w') as f:
#             f.write(f"time {text}")
#     except ValueError:
#         print("ошибка")
# a =  datetime.datetime.now()       
# log_message(a)

# 9
# import random
# def guess_game():
#     try:
#         with open("test.txt", 'w' ) as f:
#             a = random.randint(2 , 120)
#             guess = int(input("времня от 2 , 12"))
#             if guess == a:
#                 f.write(f'Игра {a}{guess}') 
#             else:
#                 f.write(f'erorr,{a}')
#     except ValueError:
#         print("Ошибка")
# guess_game()


# 10

# import math
# import random
# from datetime import datetime
# def logan_ter():
#     try:
#         nam = int(input("Ввидите число"))
#         b = random.randint(2, 20)
#         with open("test.txt", "a") as f:
#          f.write(f'{b}{nam}')
#     except ValueError:
#         print("Ошибка")
# logan_ter()