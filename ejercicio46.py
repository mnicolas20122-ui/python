a = int(input("Primer numero: "))
b = int(input("Segundo numero: "))

if a > b:
    a, b = b, a

suma = 0
for i in range(a, b + 1):
    suma += i
print("Suma:", suma)
