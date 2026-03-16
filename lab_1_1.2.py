def process_data(data):
    try:
        #словарь
        if isinstance(data, dict):
            sorted_keys = sorted(data, key=data.get)
            result = sorted_keys[:3]
        #список
        elif isinstance(data, list):
            filtered = [x for x in data if x != 0]
            positives = [x for x in filtered if x > 0]
            if len(positives) < 2:
                result = "Меньше двух положительных элементов"
            else:
                result = positives[0] * positives[1]

        #число
        elif isinstance(data, int):
            result = len(str(abs(data)))  # количество разрядов

        #строка
        elif isinstance(data, str):
            char_count = {}
            for ch in data:
                char_count[ch] = char_count.get(ch, 0) + 1
            result = char_count
        else:
            result = "Тип данных не поддерживается"

        print("Результат:", result)
    except Exception as e:
        print("Произошла ошибка:", e)
    finally:
        print("Обработка завершена")


# Примеры использования 
d = {"a": 155, "b": 314, "c": 7123, "d": 12121241231, "e": 3225}
lst = [0, -1, 5, 0, 3, 7]
num = 123456
text = "hello world"

process_data(d)     # Словарь
process_data(lst)   # Список
process_data(num)   # Число
process_data(text)  # Строка