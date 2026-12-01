def sumar_llista(llista):
    total = 0
    for e in llista:
        total += e
    return total

def multiplicar_llista(llista):
    total = 1
    for e in llista:
        total *= e
    return total

llista = []
n = int(input("Cuantos numeros quieres poner en la lista?: "))
for _ in range(n):
    llista.append(float(input("Pon un numero: ")))

print("Suma:", sumar_llista(llista))
print("Multiplicacion:", multiplicar_llista(llista))