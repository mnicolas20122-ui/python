def nums_que_comencen_per(noms):
    compt = 0
    for nom in noms:
        if nom.lower().startswith("a"):
            compt += 1
    return compt

noms = []
n = int(input("Cuantos nombres quieres poner?: "))
for _ in range(n):
    noms.append(input("Pon un nombre: "))

print("Empiezan por a:", nums_que_comencen_per(noms))