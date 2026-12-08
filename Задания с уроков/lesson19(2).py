contacts =  {}
contacts["Андрей преподователь"] = "89997777777"
contacts["Виталик трактор"] = "89111111111"
contacts["Юля таролог"] = "89999999999" 

print("(Номер андрея)")
print(contacts["Андрей преподователь"])

print()

contacts["Виталик трактор"] = "89555555555"

deleted = contacts.pop("Юля таролог")

print(f"Удалён контакт: имя {'Юля таролог'}")

print()

print(contacts)

print()

print("(Конец телефонной книжки)")
print()