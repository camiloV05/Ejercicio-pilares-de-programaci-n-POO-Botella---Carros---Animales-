from Vehiculo import Vehiculo

# Clase hija 2: Furgoneta
class Furgoneta(Vehiculo):
    def __init__(self, modelo, color):
        super().__init__(modelo, color, "Motor diésel", 4, 8, "Diésel")

    def descripcion(self):
        print("La furgoneta es perfecta para transportar pasajeros")