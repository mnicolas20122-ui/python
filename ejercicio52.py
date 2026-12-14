from functools import reduce

def Passar_a_Numero(llista):
    return reduce(lambda a, b: a * 10 + b, llista)

llista = []
n = int(input("Cuantos digitos quieres poner?: "))
for _ in range(n):
    llista.append(int(input("Pon un digito (0-9): ")))

print(Passar_a_Numero(llista))
