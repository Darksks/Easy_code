number = int(input("Введите число: "))
number2 = 0
for number in range(1,number + 1):
    number2 += number
    print(f"Сумма всех чисел от 1 до {number} равна {number2}")