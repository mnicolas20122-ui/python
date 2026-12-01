a = float(input("Introduce el primer numero: "))
b = float(input("Introduce el segundo numero: "))
op = input("Operacion (+, -, *, /, //, %, ** o base): ")

if op == "+":
    res = a + b
elif op == "-":
    res = a - b
elif op == "*":
    res = a * b
elif op == "/":
    res = a / b
elif op == "//":
    res = a // b
elif op == "%":
    res = a % b
elif op == "**":
    res = a ** b
elif op == "base":
    n = int(input("Numero entero a convertir: "))
    print("Binario:", bin(n))
    print("Octal:", oct(n))
    print("Decimal:", n)
    print("Hexadecimal:", hex(n))
    res = None

if op != "base":
    print("Resultado:", res)
    if res == int(res):
        n = int(res)
        print("Binario:", bin(n), "Octal:", oct(n), "Hex:", hex(n))