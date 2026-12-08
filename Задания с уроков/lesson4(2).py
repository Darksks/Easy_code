print("💼 ВИЗИТКА ПОЛЬЗОВАТЕЛЯ 💼")

current_year = 2026

name = input("Введите ваше имя: ")
surname = input("Введите вашу фамилию: ")
profession = input("Введите вашу профессию: ")
birth_year = int(input("Введите год вашего рождения: "))

age = current_year - birth_year

print(f"{name} {surname}")
print(f"Профессия: {profession}")
print(f"Возраст: {age}")
