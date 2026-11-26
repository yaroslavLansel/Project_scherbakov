#Вариант 28
#С начала суток прошло N секунд (N — целое). Найти количество
#полных минут, прошедших с начала последнего часа.

M = input('Введите число: ') #вводим число
while not type(M) == int: #делаем проверку
    try:
        M = int(M)
    except ValueError: #выводится при ошибке
        print('Ошибка, введите число!')
        M = input('Введите число: ')

minutes_since_last_hour = (M // 60) % 60

print(minutes_since_last_hour)