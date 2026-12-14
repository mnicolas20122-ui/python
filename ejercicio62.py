import os

os.makedirs("/home/cicles/AO/Prova", exist_ok=True)
os.chdir("/home/cicles/AO/Prova")

companys = []
nc = int(input("Cuantos compañeros quieres añadir?: "))
for _ in range(nc):
    companys.append(input("Nombre compañero: "))

professors = []
np = int(input("Cuantos profesores quieres añadir?: "))
for _ in range(np):
    professors.append(input("Nombre profesor: "))

f = open("Ex12.txt", "w")
for c in companys:
    f.write(c + "\n")
f.close()

f = open("Ex12.txt", "a")
for p in professors:
    f.write(p + "\n")
f.close()

f = open("Ex12.txt", "r")
llista_noms = f.read().splitlines()
f.close()

print(llista_noms)
