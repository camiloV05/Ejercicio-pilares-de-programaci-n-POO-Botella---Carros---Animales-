from Animal import Animal

# se crea la clase hija de caballo
class Caballo(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "praderas", "herbívora", "grande", color)

    def comunicacion(self):
        print(f"{self.nombre} relincha para comunicarse con otros caballos.")