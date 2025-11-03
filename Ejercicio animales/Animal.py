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