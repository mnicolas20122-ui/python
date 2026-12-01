def es_de_traspas(any):
    if (any % 4 == 0 and any % 100 != 0) or (any % 400 == 0):
        return True
    else:
        return False

any = int(input("Introduce un año: "))
print(es_de_traspas(any))