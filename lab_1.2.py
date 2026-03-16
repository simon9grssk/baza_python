text = input("Введите строку: ")

even_count = 0
odd_count = 0
current_length = 0

for char in text:
    if not char.isspace():
        current_length += 1
    else:
        if current_length > 0:
            if current_length % 2 == 0:
                even_count += 1
            else:
                odd_count += 1
            current_length = 0

if current_length > 0:
    if current_length % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Слов чётной длины:", even_count)
print("Слов нечётной длины:", odd_count)