limite = int(input("Calcular primos hasta el numero: "))
primers = []
for n in range(2, limite + 1):
    es_primer = True
    for d in range(2, n):
        if n % d == 0:
            es_primer = False
            break
    if es_primer:
        primers.append(n)

print(primers)
print("Total:", len(primers))
