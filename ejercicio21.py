any_actual = int(input("Any actual: "))
noms = []
naixements = []
anys_fara = []

for i in range(4):
    nom = input("Nom: ")
    naix = int(input("Any de naixement: "))
    noms.append(nom)
    naixements.append(naix)
    anys_fara.append(any_actual - naix)

print("Any actual", any_actual)
print("Nom\t\tData naixement\tAnys que fara aquest any")
for i in range(4):
    print(str(noms[i]) + "\t\t" + str(naixements[i]) + "\t\t" + str(anys_fara[i]))