cinicial = float(input("Cantidad inicial (50000 - 800000): "))
interes = float(input("Interes (0.5 - 13): "))
anys = int(input("Años (3 - 40): "))

if 50000 <= cinicial <= 800000 and 0.5 <= interes <= 13 and 3 <= anys <= 40:
    cfinal = cinicial * (1 + interes / 100) ** anys
    print("Capital final:", round(cfinal, 2))
else:
    print("Valores fuera de rango")