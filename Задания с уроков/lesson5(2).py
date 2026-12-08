total = input("Введите сумму счёта (₽): ")
people = input("Количество человек: ")
tip_percent = input("Чаевые (%): ")

# Преобразуем строки в числа
total = float(total)
people = int(people)
tip_percent = float(tip_percent)

# Вычисляем чаевые и общую сумму
tip_amount = total * tip_percent / 100
total_with_tip = total + tip_amount
per_person = total_with_tip / people

print(f"Сумма: {total} ₽")
print(f"Чаевые ({tip_percent}%): {tip_amount} ₽")
print(f"Всего с чаевыми: {total_with_tip} ₽")
print(f"Каждый платит: {per_person} ₽")