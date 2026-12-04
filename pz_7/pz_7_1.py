#Вариант28
#Дан символ C и строки S, S0. Перед каждым вхождением символа C в строку S
#Вставить строку S0.

c = input("Введите символ C: ")
s = input("Введите строку S: ")
s0 = input("Введите строку S0: ")

result = ""
for char in s:
    if char == c:
        result += s0 + char
    else:
        result += char

print(result)
