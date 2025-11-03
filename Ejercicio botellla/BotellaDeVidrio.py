from Botella import Botella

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