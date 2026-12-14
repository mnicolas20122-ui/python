def index_paraula(llista, paraula):
    if paraula in llista:
        return llista.index(paraula)
    else:
        return -1

llista = []
n = int(input("Cuantas palabras ordenadas quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon una palabra: "))

paraula = input("Que palabra quieres buscar?: ")
print(index_paraula(llista, paraula))
