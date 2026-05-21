# Новая тема
# Исключени - try/except
# используется для того чтобы заранее определить ошибку и уведомить использователей об ошибке


# try:
#     a = int(input("Ввидите номер телефона:"))
# except ValueError:
#     print("Вы ввели не число убедить, о корректности ваших данных")  


# try:
#     a = int(input("Ввидите номер телефона:"))
#     with open("number.txt" , "a") as f:
#         f.write(f'Ваш номер{a}\n')
# except ValueError:Ц
#     with open("number.txt", 'a') as f:
#     f.write("\n Пользуеть X ввел некоректные данные")



# def update_values(**kwargs):
#     try:
#         with open("log.txt", "a") as f:
#             for key, value in kwargs.items():
#                 if isinstance(value, int):
#                     f.write(f'{key} - {value + 10}\n')

#     except Exception as e:
#         print("Ошибка при работе с файлом", e)


# update_values(a=5, b=10, c="Sanjarbek")
# update_values(x=1, y=2)



# def longest_value(**kwargs):
#     try:
#         with open("log.txt", "a") as f:
#             longest = 0
#             long = None
#             for key, value in kwargs.items():
#                 if len(value) > longest:
#                     long = key
#                     f.write(f'{key} - {value}')
#                     long = key
#     except FileNotFoundError:
#         print("Ошибка работы с файлом")
# longest_value(name="Ali", city="Bishkek", job="Developer",)

    
# try:
#     a = input("Введите первый")
#     b = input("Ввидите два")
#     resulst =  a + b
#     with open("log.txt", "a") as f:
#          f.write(f'{a} - {b}')
# except ValueError:
#     print("Выводить ошибку")


# 1
# try:
#     a = int(input("ввидите чисел"))
#     print("OK")
# except ValueError:
#     print("Ошибка")

# 2
# try:
    
#     a = int(input("Введите 1чисель"))
#     b = int(input("Ввидите 2чисель"))
#     name = a / b
#     print(f'{name}')
# except ValueError:
#     print("ошибка")
# except ZeroDivisionError:
#     print("Ощибка ноль")   

# 3

# try:
#     f = open("test.txt", "r")
#     case = f.read()
#     print(case)
# except FileNotFoundError:
#     print("Ощибка тест")
# 1
# try:
#     with open("test.txt", "w") as f:
#         a = ' hello '
#         f.write(f"{a.split()}")
# except Exception as e:
#     print("Ошибка")

# 2
# try:
#     with open("test.txt", 'w') as f:
#         a = input("Пишите значение:")
#         f.write(f"{a.lower()}")
        
# except FileExistsError:
#     print("Файл не найден")
        
# 3       
# try:
#     with open("test.txt", 'a') as f:
#         a = "app;e, banana , orange"
#         f.write(f'\n{a.split()}')
# except Exception as e:
#     print("Ошибка", e)
# 4
# try:
#     with open("test.txt", 'a') as f:
#         a = input("Ввидите строку:")
#         b = a.split()
#         f.write(f'\n{len(b)}')
# except Exception as e:
#     print("Ошибка",e)

# 5
# try:
#     with open("test.txt",'a') as f:
#         c = ['python', 'is', 'very', 'powerful' ,'language']
#         for s in c:
#             if len(s) > 5:
#                 b = s
#                 f.write(f'\n{b}')
# except Exception as e:
#     print("Ошибка")3

# 7
# def process(text):
#     try:
#         with open("test.txt" , 'a') as f:
#             a =  "apple','banana','orange "
#             f.write(f'{a.split()}')
#     except Exception as e:
#             print("Ошибка")
# 9
# def process(text):
#     try:
#          with open("test.txt" , 'w') as prods:
#              a = text.lower()
#              prods.write(f'{a.split()}')
#     except Exception as e:
#         print("Ошибка" , e)
# process("  HELLO WORLD  ")
# 6

# def check_type(value):
#     try:
#         with open("test.txt", "a") as f:
#             if isinstance(value,int) is True:
#                 f.write("Это число")
#             elif isinstance(value,str) is True:
#                 f.write("Это строка")
#     except Exception as e:
#         print('ошибка')
# check_type(19)

# 8
["abc", "123", "def", "456"]
for x in input:
     if x.isdigit():
        print(x)