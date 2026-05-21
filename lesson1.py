# Контекстный менеджер
# Это работа с файлами , его можно открыть закрыть и читать 
# Работа с контекстным менеджером является безопасным так как она даже в случьи ошибки закрываеть за собой


# Для чего используеться?
# открыть - использовать - закрыть 

# ! Проблема без него 
# Если работаете с важными файлами и забываете закрыть то может быть утечка дынных

# w = write
# r = read
# a = Перезвписать

# with open("test.txt", "w") as f:
#     print(f.write("Hello world"))
    
# with open("test.txt", "r") as f:
#     print(f.read())    

# with open("test.txt", "a") as f:
#     print(f.write("\t izabek\ привет"))    

# a = 10

# что такое \n

# \n - это символ переноса строки
# \n говорит Python: перейди на новую строку
 
# Просто пример 
# print("hello\nworld")

# Вывод:

# helllo
# world

# \t - табуляция (отступ)
# print("hello\tworld")

# вывыод 
# Hello 
# word

# не повторять этих ошибок или думать что так правильно

# open() сам все создает

# Нет:

# "r" не создавет а только читает
# "w"создает
# "a"создает если нет или обновяет



# 1

# with open("test.txt", "w") as f:  
#     print(f.write("Hello\nWorld"))

# 2
# with open("test.txt", "w") as f: 
#     print(f.write("Python\nJava\nC++"))
    
# 3
# with open("test.txt", "w") as f:  
#     print(f.write("line1\nline2\nline3"))
# 4
# with open("test.txt", "w") as f:
#     name = "izabek"
#     age = 20
# print(f"Name: {name}\nAge: {age}")

# 5
# a = input("Введите текст:")
# with open("log.txt", "a") as f:
#     print(f.write(f'{a}'))




