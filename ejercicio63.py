from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, especie, edat):
        self.especie = especie
        self.edat = edat

    @abstractmethod
    def xerrar(self):
        pass

    @abstractmethod
    def mourem(self):
        pass

    def quisoc(self):
        print("Soc un", self.especie, "i tinc", self.edat, "anys")

class Cavall(Animal):
    def __init__(self, edat):
        super().__init__("Cavall", edat)

    def xerrar(self):
        print("Hiiii")

    def mourem(self):
        print("Galopo")

class Dofi(Animal):
    def __init__(self, edat):
        super().__init__("Dofi", edat)

    def xerrar(self):
        print("Iiii")

    def mourem(self):
        print("Nado")

class Abella(Animal):
    def __init__(self, edat):
        super().__init__("Abella", edat)

    def xerrar(self):
        print("Bzzz")

    def mourem(self):
        print("Volo")

    def picar(self):
        print("Pico")

class Huma(Animal):
    def __init__(self, nom, edat):
        super().__init__("Huma", edat)
        self.nom = nom

    def xerrar(self):
        print("Hola, soc", self.nom)

    def mourem(self):
        print("Camino")

class Fiet(Huma):
    def __init__(self, nom, edat, pares):
        super().__init__(nom, edat)
        self.especie = "Fiet"
        self.pares = pares

    def nompares(self):
        print("Els meus pares son:", self.pares)

class Centaure(Cavall, Huma):
    def __init__(self, nom, edat):
        Animal.__init__(self, "Centaure", edat)
        self.nom = nom

    def xerrar(self):
        print("Soc el centaure", self.nom)

    def mourem(self):
        print("Galopo i camino")

class xou:
    def __init__(self, especie="Xou", edat=1):
        self.especie = especie
        self.edat = edat

    def xerrar(self):
        print("Soc un xou")

    def mourem(self):
        print("Em moc")

    def quisoc(self):
        print("Soc un xou")

nom_huma = input("Nombre del humano: ")
edat_huma = int(input("Edad del humano: "))
nom_fiet = input("Nombre del niño: ")
edat_fiet = int(input("Edad del niño: "))
pares_fiet = [input("Nombre padre/madre 1: "), input("Nombre padre/madre 2: ")]
nom_centaure = input("Nombre del centauro: ")
edat_centaure = int(input("Edad del centauro: "))

elements = [
    Cavall(int(input("Edad del caballo: "))),
    Dofi(int(input("Edad del delfin: "))),
    Abella(int(input("Edad de la abeja: "))),
    Huma(nom_huma, edat_huma),
    Fiet(nom_fiet, edat_fiet, pares_fiet),
    Centaure(nom_centaure, edat_centaure),
    xou()
]

for e in elements:
    e.quisoc()
    e.xerrar()
    e.mourem()
