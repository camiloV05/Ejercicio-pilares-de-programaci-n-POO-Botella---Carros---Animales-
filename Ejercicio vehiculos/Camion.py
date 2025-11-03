from Vehiculo import Vehiculo

# Clase hija 3: Camión
class Camion(Vehiculo):
    def __init__(self, modelo, color):
        super().__init__(modelo, color, "Motor diésel pesado", 2, 3, "Diésel")

    def descripcion(self):
        print("El camión es un vehículo de carga diseñado para transportar materiales pesados")