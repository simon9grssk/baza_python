try:
    num = int(input("Введите число: "))
    result = 10 / num
    print("Результат деления 10 на ваше число:", result)
except ZeroDivisionError:
    print("Ошибка: деление на ноль невозможно!")
except ValueError:
    print("Ошибка: введено не число!")
finally:
    print("Блок finally выполнен — программа завершена.")