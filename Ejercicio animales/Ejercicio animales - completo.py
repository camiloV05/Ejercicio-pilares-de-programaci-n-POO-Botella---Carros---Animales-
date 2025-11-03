# Se crea la clase padre
class Animal:
    def __init__(self, nombre, edad, habitat, dieta, tamaño, color):
        self.nombre = nombre
        self.edad = edad
        self.habitat = habitat
        self.dieta = dieta
        self.tamaño = tamaño
        self.color = color

    # Se crean los metodos
    def moverse(self):
        print(f"{self.nombre} se mueve en su hábitat: {self.habitat}.")

    def comunicacion(self):
        print(f"{self.nombre} se comunica con sonidos o gestos.")

    def reproduccion(self):
        print(f"{self.nombre} se reproduce según su especie.")

    def alimentarse(self):
        print(f"{self.nombre} tiene una dieta {self.dieta}.")

    def adaptacion(self):
        print(f"{self.nombre} se adapta bien a su entorno.")

    def instintos(self):
        print(f"{self.nombre} actúa guiado por sus instintos naturales.")

    def descanso(self):
        print(f"{self.nombre} descansa parte del día para recuperar energía.")

    def sueño(self):
        print(f"{self.nombre} duerme profundamente en su ambiente natural.")

    def interaccion_social(self):
        print(f"{self.nombre} interactúa con otros seres de su especie.")


# se crea la clase hija de caballo
class Caballo(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "praderas", "herbívora", "grande", color)

    def comunicacion(self):
        print(f"{self.nombre} relincha para comunicarse con otros caballos.")


# Se crea la clase hija de cocodrilo
class Cocodrilo(Animal):
    def __init__(self, nombre, edad, tamaño):
        super().__init__(nombre, edad, "ríos y pantanos", "carnívora", tamaño, "verde oscuro")

    def comunicacion(self):
        print(f"{self.nombre} emite gruñidos para advertir su presencia.")


#Se crea la clase hija de pez
class Pez(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "océanos", "omnivora", "pequeño", color)

    def comunicacion(self):
        print(f"{self.nombre} se comunica con movimientos dentro del agua.")


# Se crea la clase hija de escarabajo
class Escarabajo(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "bosques", "herbívora", "muy pequeño", color)

    def comunicacion(self):
        print(f"{self.nombre} usa vibraciones para comunicarse con otros insectos.")


# Se crea la clase hija de pato
class Pato(Animal):
    def __init__(self, nombre, edad, color):
        super().__init__(nombre, edad, "lagos", "omnivora", "mediano", color)

    def comunicacion(self):
        print(f"{self.nombre} hace 'cuac cuac' para hablar con otros patos.")


# Codigo principal
print("----- Animales -----")

caballo = Caballo("Relámpago", 5, "marrón")
print("\n--- CABALLO ---")
print(f"Nombre: {caballo.nombre} | Edad: {caballo.edad} | Hábitat: {caballo.habitat}")
print(f"Dieta: {caballo.dieta} | Tamaño: {caballo.tamaño} | Color: {caballo.color}")
caballo.moverse()
caballo.comunicacion()
caballo.reproduccion()
caballo.alimentarse()
caballo.adaptacion()
caballo.instintos()
caballo.descanso()
caballo.sueño()
caballo.interaccion_social()

cocodrilo = Cocodrilo("Rex", 12, "grande")
print("----- COCODRILO -----")
print(f"Nombre: {cocodrilo.nombre} | Edad: {cocodrilo.edad} | Hábitat: {cocodrilo.habitat}")
print(f"Dieta: {cocodrilo.dieta} | Tamaño: {cocodrilo.tamaño} | Color: {cocodrilo.color}")
cocodrilo.moverse()
cocodrilo.comunicacion()
cocodrilo.reproduccion()
cocodrilo.alimentarse()
cocodrilo.adaptacion()
cocodrilo.instintos()
cocodrilo.descanso()
cocodrilo.sueño()
cocodrilo.interaccion_social()

pez = Pez("Nemo", 2, "naranja")
print("----- PEZ -----")
print(f"Nombre: {pez.nombre} | Edad: {pez.edad} | Hábitat: {pez.habitat}")
print(f"Dieta: {pez.dieta} | Tamaño: {pez.tamaño} | Color: {pez.color}")
pez.moverse()
pez.comunicacion()
pez.reproduccion()
pez.alimentarse()
pez.adaptacion()
pez.instintos()
pez.descanso()
pez.sueño()
pez.interaccion_social()

escarabajo = Escarabajo("Titan", 1, "negro")
print("----- ESCARABAJO -----")
print(f"Nombre: {escarabajo.nombre} | Edad: {escarabajo.edad} | Hábitat: {escarabajo.habitat}")
print(f"Dieta: {escarabajo.dieta} | Tamaño: {escarabajo.tamaño} | Color: {escarabajo.color}")
escarabajo.moverse()
escarabajo.comunicacion()
escarabajo.reproduccion()
escarabajo.alimentarse()
escarabajo.adaptacion()
escarabajo.instintos()
escarabajo.descanso()
escarabajo.sueño()
escarabajo.interaccion_social()

pato = Pato("Lucas", 3, "verde con blanco")
print("\n--- PATO ---")
print(f"Nombre: {pato.nombre} | Edad: {pato.edad} | Hábitat: {pato.habitat}")
print(f"Dieta: {pato.dieta} | Tamaño: {pato.tamaño} | Color: {pato.color}")
pato.moverse()
pato.comunicacion()
pato.reproduccion()
pato.alimentarse()
pato.adaptacion()
pato.instintos()
pato.descanso()
pato.sueño()
pato.interaccion_social()
