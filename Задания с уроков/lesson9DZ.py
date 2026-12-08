color = input("Какой цвет светофора (красный/жёлтый/зелёный): ").lower()
if color == "красный":
    print("Стой!")
elif color == "жёлтый":
    choice = input("Тормозишь или ускоряешься?: ")
    if choice == "тормозишь": 
        print("Правильно")
    elif choice == "ускоряешься":
        print("Неправильно")
elif color == "зелёный":
    print("Иди")
else:
    print("У светофора нет такого цвета")