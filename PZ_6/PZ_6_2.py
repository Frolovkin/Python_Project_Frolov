# Создать список B из элементов с нечетными номерами списка A.
n = int(input('Введи размер списка: '))
a = []
b = []
i = 0
while i < n:
    while True:
        try:
            a.append(int(input('Введи число: ')))
            break
        except ValueError:
            print('Ошибка! Введи целое число')
    i += 1
print('Исходный список:', a)
i = 0
while i < n:
    b.append(a[i])
    i += 2
print('Новый список:', b)
print('Размер списка B:', len(b))