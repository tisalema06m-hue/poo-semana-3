# Programacion Tradicional - Sin clases ni objetos
# Autor: Derick Daniel Borrero Leon

def registrar_mascota():
    nombre = input("Ingresa el nombre de la mascota: ")
    especie = input("Ingresa la especie (perro, gato, etc.): ")
    edad = input("Ingresa la edad de la mascota: ")
    return [nombre, especie, edad]

def mostrar_mascota(mascota):
    print("\n--- Informacion de la Mascota ---")
    print(f"Nombre: {mascota[0]}")
    print(f"Especie: {mascota[1]}")
    print(f"Edad: {mascota[2]} años")

print("=== Sistema de Mascotas - Tradicional ===")
mi_mascota = registrar_mascota()
mostrar_mascota(mi_mascota)
