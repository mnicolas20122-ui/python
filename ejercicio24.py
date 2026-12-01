def nums_que_comencen_per(noms, lletra):
    compt = 0
    for nom in noms:
        if nom.lower().startswith(lletra.lower()):
            compt += 1
    return compt

noms = []
n = int(input("Cuantos nombres quieres poner?: "))
for _ in range(n):
    noms.append(input("Pon un nombre: "))

lletra = input("Introduce una letra: ")
print("Empiezan por esa letra:", nums_que_comencen_per(noms, lletra))