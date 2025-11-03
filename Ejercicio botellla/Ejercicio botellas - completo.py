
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



# Se crea una clase hija para una botella de plastico
class BotellaPlastica(Botella):
    def __init__(self, capacidad):
        super().__init__("Plástico", capacidad) 

    def compatibilidad_bebidas(self):
        print("Es adecuada para bebidas frías, pero no para bebidas calientes.")

    def reutilizacion(self):
        print("Se puede reutilizar algunas veces antes de reciclarla.")

    def transparencia(self):
        print("La botella plástica es parcialmente transparente.")


# Se crea otra clase hija para la botella de vidrio
class BotellaDeVidrio(Botella):
    def __init__(self, capacidad):
        super().__init__("Vidrio", capacidad)

    def compatibilidad_bebidas(self):
        print("Es ideal para bebidas frías o calientes.")

    def reutilizacion(self):
        print("Se puede lavar y reutilizar muchas veces.")

    def transparencia(self):
        print("La botella de vidrio es completamente transparente.")


# Codigo principal
print("=== BOTELLA PLÁSTICA ===")
botella1 = BotellaPlastica("750 ml")
botella1.contener_liquidos()
botella1.facilitar_vertido()
botella1.cierre_hermetico()
botella1.transporte()
botella1.manejo()
botella1.compatibilidad_bebidas()
botella1.reutilizacion()
botella1.transparencia()

print("\n=== BOTELLA DE VIDRIO ===")
botella2 = BotellaDeVidrio("1000 ml")
botella2.contener_liquidos()
botella2.facilitar_vertido()
botella2.cierre_hermetico()
botella2.transporte()
botella2.manejo()
botella2.compatibilidad_bebidas()
botella2.reutilizacion()
botella2.transparencia()