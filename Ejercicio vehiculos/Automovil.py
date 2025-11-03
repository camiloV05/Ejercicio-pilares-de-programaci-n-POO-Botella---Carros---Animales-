from Vehiculo import Vehiculo

# Se crea la clase hija del automovil
class Automovil(Vehiculo):
    def __init__(self, modelo, color):
        super().__init__(modelo, color, "Motor de gasolina", 4, 5, "Gasolina")

    def descripcion(self):
        print("Este automóvil es ideal para uso personal")