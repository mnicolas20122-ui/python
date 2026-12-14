import random
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

def app1_llistes():
    cant = int(input("Cuantos numeros aleatorios quieres?: "))
    min_n = int(input("Valor minimo: "))
    max_n = int(input("Valor maximo: "))
    nums = [random.randint(min_n, max_n) for _ in range(cant)]
    print("Lista:", nums)
    print("Mayor:", max(nums), "Menor:", min(nums))

def app2_fitxers():
    archivo = input("Nombre del archivo (ej. datos.json): ")
    if os.path.exists(archivo):
        with open(archivo, "r") as f:
            datos = json.load(f)
    else:
        datos = []

    print("1. Ver  2. Añadir  3. Borrar todo")
    op = input("Elige: ")
    if op == "1":
        print(datos)
    elif op == "2":
        item = input("Nuevo elemento: ")
        datos.append(item)
        with open(archivo, "w") as f:
            json.dump(datos, f)
    elif op == "3":
        datos = []
        with open(archivo, "w") as f:
            json.dump(datos, f)

def app3_joc():
    limite = int(input("Adivinar entre 1 y cuanto?: "))
    num = random.randint(1, limite)
    intent = int(input("Tu numero: "))
    if intent == num:
        print("Has acertado!")
    else:
        print("Era el", num)

class Base:
    def __init__(self, nombre):
        self.nombre = nombre

    def saludar(self):
        return "Hola " + self.nombre

class Hija(Base):
    def saludar(self):
        return "Hola desde la clase hija, " + self.nombre

def app4_classes():
    nombre = input("Pon un nombre para el objeto: ")
    obj = Hija(nombre)
    print(obj.saludar())

def app5_scrap():
    import urllib.request
    url = input("Pon la URL (ej. https://olimpiadainformatica.uib.cat/): ")
    try:
        web = urllib.request.urlopen(url)
        print("Estado HTTP:", web.status)
    except Exception as e:
        print("Error:", e)

def app6_web():
    mensaje = input("Texto que mostrara la web: ").encode("utf-8")
    puerto = int(input("Puerto (ej. 8000): "))

    class Servidor(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(mensaje)

    httpd = HTTPServer(("localhost", puerto), Servidor)
    print("Abierto en http://localhost:" + str(puerto))
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        httpd.server_close()

while True:
    print("1. Llistes  2. Fitxers  3. Joc  4. Classes  5. Scrap  6. Web  0. Sortir")
    opcio = input("Opcio: ")
    if opcio == "1":
        app1_llistes()
    elif opcio == "2":
        app2_fitxers()
    elif opcio == "3":
        app3_joc()
    elif opcio == "4":
        app4_classes()
    elif opcio == "5":
        app5_scrap()
    elif opcio == "6":
        app6_web()
    elif opcio == "0":
        break
