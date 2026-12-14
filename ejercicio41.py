def elimina_duplicats(llista):
    nova = []
    for e in llista:
        if e not in nova:
            nova.append(e)
    return nova

llista = []
n = int(input("Cuantos elementos quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon un elemento: "))

print(elimina_duplicats(llista))
