def gran_de_tres(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

n1 = float(input("Pon el primer numero: "))
n2 = float(input("Pon el segundo numero: "))
n3 = float(input("Pon el tercer numero: "))
print("El mayor es:", gran_de_tres(n1, n2, n3))