# ==========================================
# Programa: Gestión de Mascotas
# Programación Orientada a Objetos (POO)
# ==========================================

# Importamos la clase Mascota desde mascota.py
from mascota import Mascota

# Creamos el primer objeto
mascota1 = Mascota("Nieve", "Gato", 6)

# Creamos el segundo objeto
mascota2 = Mascota("Kai", "Perro", 2)

# Mostramos la información de la primera mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# Mostramos la información de la segunda mascota
mascota2.mostrar_informacion()
mascota2.hacer_sonido()