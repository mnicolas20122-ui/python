a = float(input("Introduce el primer numero: "))
b = float(input("Introduce el segundo numero: "))
op = input("Operacion (+, -, *, /, //, %, **): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
elif op == "//":
    print(a // b)
elif op == "%":
    print(a % b)
elif op == "**":
    print(a ** b)