def llegir_fitxer(ruta):
    try:
        with open(ruta, "r") as f:
            return f.read()
    except FileNotFoundError:
        print("El archivo no existe")
    except Exception as e:
        print("Error al abrir:", e)

ruta = input("Pon la ruta del archivo: ")
print(llegir_fitxer(ruta))
