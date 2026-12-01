def longitud(dades):
    compt = 0
    for _ in dades:
        compt += 1
    return compt

op = input("Quieres probar una 'frase' o una 'lista'? ")
if op == "lista":
    llista = []
    n = int(input("Cuantos elementos quieres poner?: "))
    for _ in range(n):
        llista.append(input("Pon un elemento: "))
    print("Longitud:", longitud(llista))
else:
    frase = input("Pon una frase o palabra: ")
    print("Longitud:", longitud(frase))