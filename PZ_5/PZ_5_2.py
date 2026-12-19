#Чсло задам наперёда
def InvertDigits(K):
    result = 0
    while K > 0:
        digit = K % 10
        result = result * 10 + digit
        K //= 10
    return result
i = 1
while i <= 5:
    while True:
        K = input("Введите целое положительное число K: ")
        try:
            K = int(K)
            if K > 0:
                break
            print("Ошибка: число должно быть положительным.")
        except ValueError:
            print("Ошибка: введите целое число.")
    K = InvertDigits(K)
    print("Результат:", K)
    i += 1
