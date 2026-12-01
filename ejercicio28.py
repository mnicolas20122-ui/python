import random

codi = [str(random.randint(0, 9)) for _ in range(4)]

while True:
    intent = input("Pon un codigo de 4 cifras: ")
    if len(intent) != 4:
        print("Tiene que tener 4 cifras")
        continue

    encertats = 0
    for i in range(4):
        if intent[i] == codi[i]:
            encertats += 1

    coincideixen = 0
    codi_temp = list(codi)
    intent_temp = list(intent)
    for i in range(4):
        if intent_temp[i] == codi_temp[i]:
            codi_temp[i] = None
            intent_temp[i] = None

    for c in intent_temp:
        if c is not None and c in codi_temp:
            coincideixen += 1
            codi_temp.remove(c)

    print("Encertats (posicion correcta):", encertats)
    print("Coincideixen (otra posicion):", coincideixen)

    if encertats == 4:
        print("Has ganado!")
        break