s = "112341345452735"

result = {}

for char in s:
    digit = int(char)
    
    if digit in result:
        result[digit] += 1
    else:
        result[digit] = 1

print(result)