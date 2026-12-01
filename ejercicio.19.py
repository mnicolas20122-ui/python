def comptar_majuscules(cadena):
    comptador = 0
    for caracter in cadena:
        if caracter.isupper():
            comptador += 1
    return comptador


frase1 = input("Introdueix una frase: ")
print(comptar_majuscules(frase1))

frase2 = input("Introdueix una altra frase: ")
print(comptar_majuscules(frase2))