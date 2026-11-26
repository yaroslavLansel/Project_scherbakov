#Вариант 28
#Дано целое число N (> 0). Найти сумму N2 + (N + 1)2 + (N + 2)2 + ... + (2N)2

N = input("N = ")
while not type(N) == int:
    try:
        N = int(N)
    except ValueError:
        print("Ошибка, введите целое число!")
        N = input("N = ")

if N <= 0:
    print("N должно быть больше 0")
else:
    total = 0
    for k in range(N, 2 * N + 1):   # k = N, N+1, ..., 2N
        total += k * k               # прибавляем квадрат k
    print(total)