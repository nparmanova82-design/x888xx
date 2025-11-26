class Book:
    def __init__(self, muallif, nom, narx):
        self.muallif = muallif
        self.nom = nom
        self.narx = narx

        kitob = Book("Alisher Navoiy", "Xamsa", 50000)
        print(kitob.muallif, kitob.nom, kitob.narx)

#2
class Person:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

shaxs = Person("Islombek", 13)
print(shaxs.ism, shaxs.yosh)

#3
class Rectangle:
    def __init__(self, uzunlik, kenglik):
        self.uzunlik = uzunlik
        self.kenglik = kenglik

    def maydon(self):
        return self.uzunlik * self.kenglik

tortburchak = Rectangle(5, 3)
print("Maydon:", tortburchak.maydon())

#4
class Car:
    def __init__(self, model, yil):
        self.model = model
        self.yil = yil

moshina = Car("Malibu", 2022)
print(moshina.model, moshina.yil)   