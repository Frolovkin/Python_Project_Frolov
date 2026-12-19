# Создать список B из элементов с нечетными номерами списка A.
from random import randint
n = int(input('Введи размер списка: '))
a = []
i = 0
while i < n:
    a.append(randint(-20, 20))
    i += 1
print('Исходный список:', a)
b = []
i = 0
while i < n:
    b.append(a[i])
    i += 2
print('Новый список:', b)
print('Размер списка B:', len(b))
