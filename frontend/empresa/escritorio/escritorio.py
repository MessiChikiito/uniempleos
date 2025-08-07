import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json

# Cargar configuración desde config.json
with open("modulos/empresas/configuracion/config.json") as f:
    config = json.load(f)

API = config["api_base"]
ENDPOINTS = config["endpoints"]

def recargar_datos():
    for item in tree.get_children():
        tree.delete(item)
    try:
        r = requests.get(API + ENDPOINTS["read_all"])
        if r.status_code == 200:
            for e in r.json():
                tree.insert("", "end", values=(
                    e["id"], e["nombre"], e["descripcion"], e["calificacion"], e.get("fecha_creacion", "")
                ))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def crear_empresa():
    dialogo_empresa("Crear nueva empresa")

def editar_empresa():
    seleccionado = tree.focus()
    if not seleccionado:
        messagebox.showwarning("Seleccionar", "Seleccione una empresa.")
        return
    valores = tree.item(seleccionado, "values")
    dialogo_empresa("Editar empresa", valores)

def eliminar_empresa():
    seleccionado = tree.focus()
    if not seleccionado:
        messagebox.showwarning("Seleccionar", "Seleccione una empresa.")
        return
    id_emp = tree.item(seleccionado, "values")[0]
    if messagebox.askyesno("Eliminar", "¿Seguro que desea eliminar esta empresa?"):
        try:
            r = requests.delete(API + ENDPOINTS["delete"].replace("{id}", str(id_emp)))
            if r.status_code == 200:
                recargar_datos()
                messagebox.showinfo("Éxito", "Empresa eliminada.")
            else:
                messagebox.showerror("Error", r.text)
        except Exception as e:
            messagebox.showerror("Error", str(e))

def dialogo_empresa(titulo, datos=None):
    ventana = tk.Toplevel(root)
    ventana.title(titulo)

    tk.Label(ventana, text="Nombre:").grid(row=0, column=0)
    nombre = tk.Entry(ventana)
    nombre.grid(row=0, column=1)

    tk.Label(ventana, text="Descripción:").grid(row=1, column=0)
    descripcion = tk.Entry(ventana)
    descripcion.grid(row=1, column=1)

    tk.Label(ventana, text="Calificación:").grid(row=2, column=0)
    calificacion = tk.Entry(ventana)
    calificacion.grid(row=2, column=1)

    tk.Label(ventana, text="Fecha creación (YYYY-MM-DD):").grid(row=3, column=0)
    fecha = tk.Entry(ventana)
    fecha.grid(row=3, column=1)

    if datos:
        id_emp, nom, desc, calif, fec = datos
        nombre.insert(0, nom)
        descripcion.insert(0, desc)
        calificacion.insert(0, calif)
        fecha.insert(0, fec)

    def guardar():
        payload = {
            "nombre": nombre.get(),
            "descripcion": descripcion.get(),
            "calificacion": float(calificacion.get()),
            "fecha_creacion": fecha.get()
        }
        try:
            if datos:
                r = requests.put(API + ENDPOINTS["update"].replace("{id}", str(id_emp)), json=payload)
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

    tk.Button(ventana, text="Guardar", command=guardar).grid(row=4, columnspan=2)

# Ventana principal
root = tk.Tk()
root.title("Gestión de Empresas")

# Tabla
cols = ("ID", "Nombre", "Descripción", "Calificación", "Fecha creación")
tree = ttk.Treeview(root, columns=cols, show="headings")
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=150)
tree.pack(fill="both", expand=True, padx=10, pady=10)

# Botonera
botonera = tk.Frame(root)
botonera.pack(pady=10)

tk.Button(botonera, text="Nuevo", command=crear_empresa).pack(side="left", padx=5)
tk.Button(botonera, text="Editar", command=editar_empresa).pack(side="left", padx=5)
tk.Button(botonera, text="Eliminar", command=eliminar_empresa).pack(side="left", padx=5)
tk.Button(botonera, text="Recargar", command=recargar_datos).pack(side="left", padx=5)

recargar_datos()
root.mainloop()
