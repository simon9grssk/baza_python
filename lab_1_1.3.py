arr = [5, 2, 9, 1, 7, 1]
min_index = arr.index(min(arr))
print("Индекс первого минимального элемента:", min_index)
matrix = [
    [3, 5, 2],
    [1, 1, 7],
    [4, 9, 6]
]
max_val = matrix[0][0]
max_pos = (0, 0) 

for i, row in enumerate(matrix):
    for j, val in enumerate(row):
        if val > max_val:
            max_val = val
            max_pos = (i, j)
print("Наибольший элемент находится в строке", max_pos[0], "и столбце", max_pos[1])