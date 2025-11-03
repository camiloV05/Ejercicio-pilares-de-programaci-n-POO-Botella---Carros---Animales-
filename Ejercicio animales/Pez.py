from Animal import Animal

#Se crea la clase hija de pez
class Pez(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "océanos", "omnivora", "pequeño", color)

    def comunicacion(self):
        print(f"{self.nombre} se comunica con movimientos dentro del agua.")