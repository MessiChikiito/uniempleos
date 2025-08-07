import json

def cargar_configuracion():
    with open("modulos/empresas/configuracion/config.json") as f:
        return json.load(f)
