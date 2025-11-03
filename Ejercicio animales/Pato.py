from Animal import Animal

# Se crea la clase hija de pato
class Pato(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "lagos", "omnivora", "mediano", color)

    def comunicacion(self):
        print(f"{self.nombre} hace 'cuac cuac' para hablar con otros patos.")