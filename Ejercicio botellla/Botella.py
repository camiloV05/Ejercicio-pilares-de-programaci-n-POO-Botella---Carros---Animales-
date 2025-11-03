# Se crea la clase padre
class Botella:
    def __init__(self, material, capacidad):
        self.material = material
        self.capacidad = capacidad

    def contener_liquidos(self):
        print("Esta botella puede contener diferentes tipos de líquidos")

    def facilitar_vertido(self):
        print("El diseño de la botella facilita el vertido del contenido")

    def cierre_hermetico(self):
        print("La tapa asegura un cierre hermético para evitar derrames")

    def transporte(self):
        print("La botella es fácil de transportar a cualquier lugar")

    def manejo(self):
        print("Su forma permite un manejo cómodo y seguro")