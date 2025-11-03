from Botella import Botella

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