# Se crea la clase padre
class Vehiculo:
    def __init__(self, modelo, color, motor, puertas, pasajeros, combustible):
        self.modelo = modelo
        self.color = color
        self.motor = motor
        self.puertas = puertas
        self.pasajeros = pasajeros
        self.combustible = combustible

    # Se crean los metodos
    def arranque(self):
        print("El vehículo arranca suavemente")

    def apagado(self):
        print("El vehículo se apaga correctamente")

    def aceleracion_frenado(self):
        print("El vehículo acelera y frena correctamente")

    def sistema_direccion(self):
        print("El sistema de direccion funciona correctamente")

    def climatizacion(self):
        print("El sistema de climatización mantiene la temperatura agradable")

    def tipo_seguridad(self):
        print("El vehículo cuenta con cinturones de seguridad y bolsas de aire")

    def luces(self):
        print("Las luces se encienden correctamente")

    def sistema_ventanas(self):
        print("Las ventanas se abren y cierran correctamente")

    def sistema_espejo(self):
        print("Los espejos se ajustan correctamente")