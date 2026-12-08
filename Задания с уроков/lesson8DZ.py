Birthday = int(input("Введите год вашего рождения: "))
Current_year = int(input("Введите текущий год: "))

Age = Current_year - Birthday

if Age < 18:
    print("Ребёнок")

elif 18 <= Age < 65:
    print("Рабочий возраст")

else:
    print("Пенсионер") 