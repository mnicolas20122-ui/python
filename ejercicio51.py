def lenp(frase):
    return list(map(len, frase.split()))

frase = input("Pon una frase: ")
print(lenp(frase))
