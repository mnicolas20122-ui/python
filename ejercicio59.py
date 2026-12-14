pot = int(input("Pon una potencia: "))
llista = []
n = int(input("Cuantos numeros quieres poner en la lista?: "))
for _ in range(n):
    llista.append(float(input("Pon un numero: ")))

res = [x ** pot for x in llista]
print(res)
