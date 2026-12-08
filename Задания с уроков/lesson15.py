call_count = 0
def track():        
    global call_count
    call_count += 1
    print(f'Функция вызвана {call_count}  раз')
track()
track()
track()
track()
track()
    
    