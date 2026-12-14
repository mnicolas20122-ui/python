def elements_parells(llista):
    for i in range(0, len(llista), 2):
        print(llista[i])

llista = []
n = int(input("Cuantas palabras quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon una palabra: "))

elements_parells(llista)
