discount = 0
def apply_secret_discount():
    global discount
    print(f"[Отладка] Текущее значение скидки перед вызовом: {discount}%")  
    
    if discount >= 30:
        print("Тайный покупатель больше не поможет")
    else:
        old_discount = discount
        discount += 5
        print(f"Скидка увеличена с {old_discount}% до {discount}%")
    
    print("-" * 30)  


apply_secret_discount()
apply_secret_discount()
apply_secret_discount()
