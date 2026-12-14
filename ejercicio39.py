def hi_ha_duplicats(llista):
    for e in llista:
        if llista.count(e) > 1:
            return True
    return False

llista = []
n = int(input("Cuantos elementos quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon un elemento: "))

print(hi_ha_duplicats(llista))
