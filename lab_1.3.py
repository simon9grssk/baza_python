import random

n = int(input("выберите кол-во элементов списка : "))

numbers = [random.randint(1, 10) for _ in range(n)]

print("список: ", numbers)

unique = [num for num in numbers if numbers.count(num) == 1] #[что_добавляем for элемент in список if условие]

print("элементы, встречающиеся один раз: ", unique)

sum = numbers[0] + numbers[-1]
print('сумма первого и последнего элемента: ', sum )
