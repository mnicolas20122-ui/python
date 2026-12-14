num = int(input("Pon un numero menor de 100: "))
if num < 100:
    suma = 0
    actual = num - 4
    while actual > 0:
        suma += actual ** 2
        actual -= 4
    print("Suma:", suma)
