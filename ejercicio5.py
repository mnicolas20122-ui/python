def gran(a, b):
    if a > b:
        return a
    else:
        return b

n1 = float(input("Pon el primer numero: "))
n2 = float(input("Pon el segundo numero: "))
print("El mayor es:", gran(n1, n2))

n3 = float(input("Pon otro primer numero: "))
n4 = float(input("Pon otro segundo numero: "))
print("El mayor es:", gran(n3, n4))