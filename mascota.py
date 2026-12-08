# ==========================================
# Programa: Gestión de Mascotas
# Programación Orientada a Objetos (POO)
# ==========================================

# Creación de la clase Mascota
class Mascota:

    # Constructor: define los atributos de cada mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método para mostrar la información de la mascota
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print("Nombre  :", self.nombre)
        print("Especie :", self.especie)
        print("Edad    :", self.edad, "años")

    # Método para representar el sonido de la mascota
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(self.nombre, "dice: ¡Guau, guau!")
        elif self.especie.lower() == "gato":
            print(self.nombre, "dice: ¡Miau, miau!")
        else:
            print(self.nombre, "hace un sonido.")