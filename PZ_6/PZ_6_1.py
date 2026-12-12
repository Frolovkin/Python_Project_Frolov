# Проверить чередование положительных и отрицательных чисел.
n = int(input('Введи размер списка: '))
a = []
i = 0
while i < n:
    while True:
        try:
            k = int(input('Введи число: '))
            if k != 0:
                a.append(k)
                break
            else:
                print('Число не должно быть равно 0')
        except ValueError:
            print('Ошибка! Введи целое число')
    i += 1
print('Исходный список:', a)
k = 0
i = 1
while i < n:
    if (a[i] > 0 and a[i - 1] > 0) or (a[i] < 0 and a[i - 1] < 0):
        k = i + 1
        break
    i += 1
print('Результат:', k)