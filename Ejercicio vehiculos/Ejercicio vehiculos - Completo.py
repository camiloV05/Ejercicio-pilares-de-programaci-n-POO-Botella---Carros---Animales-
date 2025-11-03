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


# Se crea la clase hija del automovil
class Automovil(Vehiculo):
    def __init__(self, modelo, color):
        super().__init__(modelo, color, "Motor de gasolina", 4, 5, "Gasolina")

    def descripcion(self):
        print("Este automóvil es ideal para uso personal")


# Clase hija 2: Furgoneta
class Furgoneta(Vehiculo):
    def __init__(self, modelo, color):
        super().__init__(modelo, color, "Motor diésel", 4, 8, "Diésel")

    def descripcion(self):
        print("La furgoneta es perfecta para transportar pasajeros")


# Clase hija 3: Camión
class Camion(Vehiculo):
    def __init__(self, modelo, color):
        super().__init__(modelo, color, "Motor diésel pesado", 2, 3, "Diésel")

    def descripcion(self):
        print("El camión es un vehículo de carga diseñado para transportar materiales pesados")


# Codigo principal
print("----- AUTOMÓVIL -----")
auto = Automovil("Sedan", "Rojo")
auto.descripcion()
auto.arranque()
auto.aceleracion_frenado()
auto.sistema_direccion()
auto.climatizacion()
auto.tipo_seguridad()
auto.luces()
auto.sistema_ventanas()
auto.sistema_espejo()
auto.apagado()

print("----- FURGONETA -----")
van = Furgoneta("Van", "Blanca")
van.descripcion()
van.arranque()
van.aceleracion_frenado()
van.sistema_direccion()
van.climatizacion()
van.tipo_seguridad()
van.luces()
van.sistema_ventanas()
van.sistema_espejo()
van.apagado()

print("----- CAMIÓN -----")
truck = Camion("Big Truck", "Azul")
truck.descripcion()
truck.arranque()
truck.aceleracion_frenado()
truck.sistema_direccion()
truck.climatizacion()
truck.tipo_seguridad()
truck.luces()
truck.sistema_ventanas()
truck.sistema_espejo()
truck.apagado()