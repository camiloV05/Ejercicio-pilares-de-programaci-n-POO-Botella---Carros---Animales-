from Animal import Animal

# Se crea la clase hija de escarabajo
class Escarabajo(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "bosques", "herbívora", "muy pequeño", color)

    def comunicacion(self):
        print(f"{self.nombre} usa vibraciones para comunicarse con otros insectos.")