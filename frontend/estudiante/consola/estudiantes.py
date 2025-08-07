import requests
import json

# Cargar configuración desde config.json
with open("modulos/estudiantes/configuracion/config.json") as f:
    config = json.load(f)

API = config["api_base"]
ENDPOINTS = config["endpoints"]

def menu():
    print("\n===== Menú Estudiantes =====")
    print("1. Ingresar nuevo estudiante")
    print("2. Listar estudiantes")
    print("3. Obtener estudiante por ID")
    print("4. Actualizar estudiante")
    print("5. Eliminar estudiante")
    print("6. Salir")

def ingresar():
    nombres = input("Nombres: ")
    apellidos = input("Apellidos: ")
    correo = input("Correo: ")
    carrera = input("Carrera: ")
    semestre = int(input("Semestre: "))
    r = requests.post(f"{API}{ENDPOINTS['create']}", json={
        "nombres": nombres,
        "apellidos": apellidos,
        "correo": correo,
        "carrera": carrera,
        "semestre": semestre
    })
    print(r.json())

def listar():
    r = requests.get(f"{API}{ENDPOINTS['read_all']}")
    for e in r.json():
        print(e)

def obtener():
    id = input("ID del estudiante: ")
    url = ENDPOINTS["read_one"].replace("{id}", id)
    r = requests.get(f"{API}{url}")
    print(r.json() if r.status_code == 200 else "Estudiante no encontrado.")

def actualizar():
    id = input("ID a actualizar: ")
    nombres = input("Nuevos nombres: ")
    apellidos = input("Nuevos apellidos: ")
    correo = input("Nuevo correo: ")
    carrera = input("Nueva carrera: ")
    semestre = int(input("Nuevo semestre: "))
    url = ENDPOINTS["update"].replace("{id}", id)
    r = requests.put(f"{API}{url}", json={
        "nombres": nombres,
        "apellidos": apellidos,
        "correo": correo,
        "carrera": carrera,
        "semestre": semestre
    })
    print(r.json())

def eliminar():
    id = input("ID a eliminar: ")
    url = ENDPOINTS["delete"].replace("{id}", id)
    r = requests.delete(f"{API}{url}")
    print(r.json())

if __name__ == "__main__":
    while True:
        menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1": ingresar()
        elif opcion == "2": listar()
        elif opcion == "3": obtener()
        elif opcion == "4": actualizar()
        elif opcion == "5": eliminar()
        elif opcion == "6": break
        else: print("Opción inválida.")
