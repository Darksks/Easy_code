weather = int(input("Какая погода на улице: ")) 

if weather <0: 
    print("Мороз, одевайся тепло") 

elif weather <15:
    print("Прохладно, возьми куртку")

else:
    print("Тепло, можно идти без куртки")