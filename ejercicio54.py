def concatenar(l1, l2, connector):
    return [a + connector + b for a, b in zip(l1, l2)]

l1 = []
l2 = []
n = int(input("Cuantos pares de palabras quieres concatenar?: "))
for _ in range(n):
    l1.append(input("Palabra primera lista: "))
for _ in range(n):
    l2.append(input("Palabra segunda lista: "))

connector = input("Pon el conector (ej. -): ")
print(concatenar(l1, l2, connector))
