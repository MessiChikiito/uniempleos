import requests
import json

# === Configuración empresas ===
with open("../../modulos/empresas/configuracion/config.json") as f:

    config = json.load(f)

API = config["api_base"]
ENDPOINTS = config["endpoints"]

def menu_empresas():
    print("\n===== Menú Empresas =====")
    print("1. Crear empresa")
    print("2. Listar empresas")
    print("3. Buscar por ID")
    print("4. Actualizar empresa")
    print("5. Eliminar empresa")
    print("6. Volver")

def crear_empresa():
    nombre = input("Nombre: ")
    descripcion = input("Descripción: ")
    calificacion = float(input("Calificación (1-5): "))
    fecha = input("Fecha de creación (YYYY-MM-DD): ")
    r = requests.post(f"{API}{ENDPOINTS['create']}", json={
        "nombre": nombre,
        "descripcion": descripcion,
        "calificacion": calificacion,
        "fecha_creacion": fecha
    })
    print(r.json())

def listar_empresas():
    r = requests.get(f"{API}{ENDPOINTS['read_all']}")
    for e in r.json():
        print(e)

def buscar_empresa():
    id = input("ID de la empresa: ")
    url = ENDPOINTS["read_one"].replace("{id}", id)
    r = requests.get(f"{API}{url}")
    print(r.json() if r.status_code == 200 else "Empresa no encontrada.")

def actualizar_empresa():
    id = input("ID a actualizar: ")
    nombre = input("Nuevo nombre: ")
    descripcion = input("Nueva descripción: ")
    calificacion = float(input("Nueva calificación: "))
    fecha = input("Nueva fecha de creación (YYYY-MM-DD): ")
    url = ENDPOINTS["update"].replace("{id}", id)
    r = requests.put(f"{API}{url}", json={
        "nombre": nombre,
        "descripcion": descripcion,
        "calificacion": calificacion,
        "fecha_creacion": fecha
    })
    print(r.json())

def eliminar_empresa():
    id = input("ID a eliminar: ")
    url = ENDPOINTS["delete"].replace("{id}", id)
    r = requests.delete(f"{API}{url}")
    print(r.json())

# === Ejecutar si se llama directamente ===
if __name__ == "__main__":
    while True:
        menu_empresas()
        opcion = input("Opción: ")
        if opcion == "1": crear_empresa()
        elif opcion == "2": listar_empresas()
        elif opcion == "3": buscar_empresa()
        elif opcion == "4": actualizar_empresa()
        elif opcion == "5": eliminar_empresa()
        elif opcion == "6": break
        else: print("Opción inválida.")
