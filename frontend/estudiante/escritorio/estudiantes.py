import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json

# Cargar configuración desde config.json
with open("modulos/estudiantes/configuracion/config.json") as f:
    config = json.load(f)

API = config["api_base"]
ENDPOINTS = config["endpoints"]

def recargar_datos():
    for item in tree.get_children():
        tree.delete(item)
    try:
        r = requests.get(API + ENDPOINTS["read_all"])
        if r.status_code == 200:
            for est in r.json():
                tree.insert("", "end", values=(
                    est["id"], est["nombres"], est["apellidos"], est["correo"],
                    est["carrera"], est["semestre"]
                ))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def crear_estudiante():
    dialogo_estudiante("Crear nuevo estudiante")

def editar_estudiante():
    seleccionado = tree.focus()
    if not seleccionado:
        messagebox.showwarning("Seleccionar", "Seleccione un estudiante.")
        return
    valores = tree.item(seleccionado, "values")
    dialogo_estudiante("Editar estudiante", valores)

def eliminar_estudiante():
    seleccionado = tree.focus()
    if not seleccionado:
        messagebox.showwarning("Seleccionar", "Seleccione un estudiante.")
        return
    id_est = tree.item(seleccionado, "values")[0]
    if messagebox.askyesno("Eliminar", "¿Seguro que desea desaparecer este estudiante?"):
        try:
            r = requests.delete(API + ENDPOINTS["delete"].replace("{id}", str(id_est)))
            if r.status_code == 200:
                recargar_datos()
                messagebox.showinfo("Éxito", "Estudiante desparecido correctamente.")
            else:
                messagebox.showerror("Error 22", r.text)
        except Exception as e:
            messagebox.showerror("Error 22", str(e))

def dialogo_estudiante(titulo, datos=None):
    ventana = tk.Toplevel(root)
    ventana.title(titulo)

    tk.Label(ventana, text="Nombres:").grid(row=0, column=0)
    nombres = tk.Entry(ventana)
    nombres.grid(row=0, column=1)

    tk.Label(ventana, text="Apellidos:").grid(row=1, column=0)
    apellidos = tk.Entry(ventana)
    apellidos.grid(row=1, column=1)

    tk.Label(ventana, text="Correo:").grid(row=2, column=0)
    correo = tk.Entry(ventana)
    correo.grid(row=2, column=1)

    tk.Label(ventana, text="Carrera:").grid(row=3, column=0)
    carrera = tk.Entry(ventana)
    carrera.grid(row=3, column=1)

    tk.Label(ventana, text="Semestre:").grid(row=4, column=0)
    semestre = tk.Entry(ventana)
    semestre.grid(row=4, column=1)

    if datos:
        id_est, nom, ape, corr, carr, sem = datos
        nombres.insert(0, nom)
        apellidos.insert(0, ape)
        correo.insert(0, corr)
        carrera.insert(0, carr)
        semestre.insert(0, sem)

    def guardar():
        payload = {
            "nombres": nombres.get(),
            "apellidos": apellidos.get(),
            "correo": correo.get(),
            "carrera": carrera.get(),
            "semestre": int(semestre.get())
        }
        try:
            if datos:
                r = requests.put(API + ENDPOINTS["update"].replace("{id}", str(id_est)), json=payload)
            else:
                r = requests.post(API + ENDPOINTS["create"], json=payload)
            if r.status_code in [200, 201]:
                recargar_datos()
                ventana.destroy()
                messagebox.showinfo("Éxito", "Operación exitosa.")
            else:
                messagebox.showerror("Error", r.text)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(ventana, text="Guardar", command=guardar).grid(row=5, columnspan=2)

# Ventana principal
root = tk.Tk()
root.title("Gestión de Estudiantes")

# Tabla
cols = ("ID", "Nombres", "Apellidos", "Correo", "Carrera", "Semestre")
tree = ttk.Treeview(root, columns=cols, show="headings")
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)
tree.pack(fill="both", expand=True, padx=10, pady=10)

# Botones
botonera = tk.Frame(root)
botonera.pack(pady=10)

tk.Button(botonera, text="Nuevo", command=crear_estudiante).pack(side="left", padx=5)
tk.Button(botonera, text="Editar", command=editar_estudiante).pack(side="left", padx=5)
tk.Button(botonera, text="Eliminar", command=eliminar_estudiante).pack(side="left", padx=5)
tk.Button(botonera, text="Recargar", command=recargar_datos).pack(side="left", padx=5)

recargar_datos()
root.mainloop()
