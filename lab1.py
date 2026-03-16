
import random 
random_data = random.randint(-99, 99)
user_data = int(input("Введите число; "))

if user_data > random_data : 
    print('Вы ввели больше загаданного программой число')
    if user_data < random_data : 
        print('Вы ввели меньше загаданного программой число ') 
        if user_data == random_data: 
         print("Вы ввели тоже число что и программа ") 

print('Программа ввела число : ', random_data)