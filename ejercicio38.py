def esta_ordenada(llista):
    if llista == sorted(llista):
        return "esta ordenada de forma ascendent"
    elif llista == sorted(llista, reverse=True):
        return "esta ordenada de forma descendent"
    else:
        return "no esta ordenada"

llista = []
n = int(input("Cuantos numeros quieres poner?: "))
for _ in range(n):
    llista.append(float(input("Pon un numero: ")))

print(esta_ordenada(llista))
