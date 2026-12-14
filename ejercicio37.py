def eliminarcapicua(llista):
    return llista[1:-1]

llista = []
n = int(input("Cuantos elementos quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon un elemento: "))

print(eliminarcapicua(llista))
