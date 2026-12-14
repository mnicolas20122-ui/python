num = input("Pon un numero: ")
for c in num:
    if c.isdigit():
        d = int(c)
        if d % 2 == 0:
            print(d)
