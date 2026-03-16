def nod(a, b):
    while b != 0:
        a, b = b, a % b
    return a
try:
    print(nod(34, 51))  
    a = 288 % 12
    print(a)
except ValueError:
    print("Ошибка: введено не число!")
finally:
    print("Блок finally выполнен — программа завершена.")