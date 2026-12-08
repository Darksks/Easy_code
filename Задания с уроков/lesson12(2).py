subaru = 0
for i in range(10):
    subaru = int(input("Введите число: "))
    if subaru < 0:
        continue
    subaru += subaru
print(subaru)