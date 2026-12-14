num = int(input("Pon un numero (1 - 20): "))
if 1 <= num <= 20:
    for i in range(1, 11):
        print(num, "x", i, "=", num * i)
