def mostrar_majors_que(tupla, num):
    for e in tupla:
        if e > num:
            print(e)

llista = []
n = int(input("Cuantos numeros quieres poner?: "))
for i in range(n):
    val = int(input("Introduce un numero: "))
    llista.append(val)

limite = int(input("Mostrar mayores que (ej. 18): "))
tupla_nums = tuple(llista)
mostrar_majors_que(tupla_nums, limite)