def coincideix(llista):
    compt = 0
    for i, valor in enumerate(llista):
        if i == valor:
            compt += 1
    return compt

llista = []
n = int(input("Cuantos numeros quieres poner?: "))
for _ in range(n):
    llista.append(int(input("Pon un numero: ")))

print(coincideix(llista))
