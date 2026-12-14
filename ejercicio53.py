def filtrar_lletra(llista, lletra):
    return list(filter(lambda p: p.startswith(lletra), llista))

llista = []
n = int(input("Cuantas palabras quieres poner?: "))
for _ in range(n):
    llista.append(input("Pon una palabra: "))

lletra = input("Pon la letra inicial: ")
print(filtrar_lletra(llista, lletra))
