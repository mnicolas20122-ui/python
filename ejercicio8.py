def es_vocal(c):
    if c.lower() in ["a", "e", "i", "o", "u", "à", "è", "é", "í", "ò", "ó", "ú"]:
        return True
    else:
        return False

letra = input("Pon un caracter: ")
print(es_vocal(letra))