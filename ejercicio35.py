num = input("Pon un numero: ")
suma = 0
for c in num:
    if c.isdigit():
        suma += int(c)

print("Suma:", suma)
if suma % 2 == 0:
    print("Es parell")
else:
    print("Es senar")
