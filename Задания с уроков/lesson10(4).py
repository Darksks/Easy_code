while True:
    n = int(input("Введите число: "))
    
    if n == -1:
        print("Bye bye")
        break
    
    square = n ** 2   # это квадрат
    cube = n ** 3     # это куб
    
    print(square, cube)
