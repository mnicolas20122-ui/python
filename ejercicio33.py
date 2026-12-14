vegades = int(input("Cuantas veces quieres repetir la serie del 1 al 15?: "))
for _ in range(vegades):
    for n in range(1, 16):
        print(n, end=" ")
    print()
