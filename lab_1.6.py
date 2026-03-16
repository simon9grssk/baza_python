numbers = (1, 0, 5, 0, 3, 0, 4)

count_zeros = 0
for num in numbers:
    if num == 0:
        count_zeros += 1

print("кол-во нулевых элементов:", count_zeros)






numbers = (1, 0, 5, 0, 3, 45, 7)

count_zeros = numbers.count(0)

print("Количество нулевых элементов:", count_zeros)