n_max = int(input("Desde que numero empieza la piramide?: "))
for inici in range(n_max, 0, -1):
    for n in range(inici, 0, -1):
        print(n, end=" ")
    print()
