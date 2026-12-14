limite = int(input("Hasta que numero quieres ver pares e impares?: "))
for i in range(2, limite + 1, 2):
    print(i, end=" ")
print()
for i in range(1, limite + 1, 2):
    print(i, end=" ")
print()
