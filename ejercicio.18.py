def filtrar_paraules(llista, x):
    resultat = []
    for paraula in llista:
        if len(paraula) > x:
            resultat.append(paraula)
    return resultat


# Ejemplo de uso:
paraules = ["sol", "ordinador", "xarxa", "programacio", "gat"]
minim = int(input("Longitud mínima (x): "))

filtrades = filtrar_paraules(paraules, minim)
print("Paraules amb més de", minim, "caràcters:", filtrades)