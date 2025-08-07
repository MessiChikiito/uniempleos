import json

def cargar_configuracion(path="modulos/estudiantes/configuracion/config.json"):
    with open(path) as f:
        return json.load(f)
