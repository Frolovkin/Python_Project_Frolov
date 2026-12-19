# Проверить чередование положительных и отрицательных чисел.
from random import randint
n = int(input('Введи размер списка: '))
a = []
i = 0
while i < n:
    num = randint(-20, 20)
    if num != 0:
        a.append(num)
        i += 1
print('Исходный список:', a)
i = 1
k = 0
while i < n:
    if a[i] * a[i - 1] > 0:
        k = i + 1
        break
    i += 1
print('Результат:', k)

