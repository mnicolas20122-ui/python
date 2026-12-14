max_ast = int(input("Cuantos asteriscos tiene la punta?: "))
for i in range(1, max_ast + 1):
    print("*" * i)
for i in range(max_ast - 1, 0, -1):
    print("*" * i)
    