def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Aviso: intentas dividir entre cero")
        return None

a = float(input("Pon el dividendo: "))
b = float(input("Pon el divisor: "))
print(dividir(a, b))
