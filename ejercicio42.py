def crear_llista_fitxer(fitxer):
    f = open(fitxer, "r")
    text = f.read()
    f.close()
    return text.split()

fitxer = input("Pon el nombre o ruta del archivo: ")
print(crear_llista_fitxer(fitxer))
