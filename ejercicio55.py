def llista_a_dict(llista):
    return {valor: i for i, valor in enumerate(llista)}

llista = []
n = int(input("Cuantos elementos quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon un elemento: "))

print(llista_a_dict(tuple(llista)))
