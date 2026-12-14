import random

def llista_20_elements():
    l = []
    for _ in range(20):
        l.append(random.randint(1, 100))
    return l

def hi_ha_duplicats(llista):
    for e in llista:
        if llista.count(e) > 1:
            return True
    return False

input("Pulsa Enter para generar la lista de 20 numeros...")
llista = llista_20_elements()
print(llista)
print("Hay duplicados?:", hi_ha_duplicats(llista))
