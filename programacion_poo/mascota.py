# Programa principal - POO
# Autor: Derick Daniel Borrero Leon

from mascota import Mascota

def main():
    print("=== SISTEMA DE MASCOTAS - POO ===")
    
    # Crear 2 mascotas
    mascota1 = Mascota("Firulais", "perro", 3)
    mascota2 = Mascota("Michi", "gato", 2)

    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

if __name__ == "__main__":
    main()
