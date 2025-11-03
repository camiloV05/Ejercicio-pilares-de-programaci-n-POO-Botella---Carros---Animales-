from Animal import Animal

# Se crea la clase hija de cocodrilo
class Cocodrilo(Animal):
    def __init__(self, nombre, edad, tamaño):
        super().__init__(nombre, edad, "ríos y pantanos", "carnívora", tamaño, "verde oscuro")

    def comunicacion(self):
        print(f"{self.nombre} emite gruñidos para advertir su presencia.")