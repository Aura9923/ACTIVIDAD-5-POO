import json
import os
import tkinter as tk
from tkinter import messagebox, ttk

ARCHIVO = "estudiantes.json"

ventana = tk.Tk()
ventana.title("CRUD de estudiantes")
ventana.geometry("700x430")

tk.Label(ventana, text="Registro de estudiantes", font=("Arial", 17, "bold")).pack(pady=10)

formulario = tk.Frame(ventana)
formulario.pack()

tk.Label(formulario, text="ID").grid(row=0, column=0, padx=5, pady=5)
entrada_id = tk.Entry(formulario, width=25)
entrada_id.grid(row=0, column=1, padx=5, pady=5)

tk.Label(formulario, text="Nombre").grid(row=0, column=2, padx=5, pady=5)
entrada_nombre = tk.Entry(formulario, width=25)
entrada_nombre.grid(row=0, column=3, padx=5, pady=5)

tk.Label(formulario, text="Programa").grid(row=1, column=0, padx=5, pady=5)
entrada_programa = tk.Entry(formulario, width=25)
entrada_programa.grid(row=1, column=1, padx=5, pady=5)

tk.Label(formulario, text="Semestre").grid(row=1, column=2, padx=5, pady=5)
entrada_semestre = tk.Entry(formulario, width=25)
entrada_semestre.grid(row=1, column=3, padx=5, pady=5)

columnas = ("ID", "Nombre", "Programa", "Semestre")
tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=10)

for columna in columnas:
    tabla.heading(columna, text=columna)
    tabla.column(columna, width=160, anchor="center")

tabla.pack(pady=10)

def cargar():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            try:
                return json.load(archivo)
            except:
                return []
    return []

def guardar(datos):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

def limpiar():
    for entrada in (entrada_id, entrada_nombre, entrada_programa, entrada_semestre):
        entrada.delete(0, tk.END)

def datos_formulario():
    codigo = entrada_id.get().strip()
    nombre = entrada_nombre.get().strip()
    programa = entrada_programa.get().strip()
    semestre = entrada_semestre.get().strip()
    if not codigo or not nombre or not programa or not semestre:
        messagebox.showwarning("Aviso", "Debes llenar todos los campos")
        return None
    return {"id": codigo, "nombre": nombre, "programa": programa, "semestre": semestre}

def mostrar():
    tabla.delete(*tabla.get_children())
    for e in cargar():
        tabla.insert("", tk.END, values=(e["id"], e["nombre"], e["programa"], e["semestre"]))

def crear():
    estudiante = datos_formulario()
    if estudiante is None:
        return
    datos = cargar()
    if any(e["id"] == estudiante["id"] for e in datos):
        messagebox.showerror("Error", "Ese ID ya existe")
        return
    datos.append(estudiante)
    guardar(datos)
    mostrar()
    limpiar()

def actualizar():
    estudiante = datos_formulario()
    if estudiante is None:
        return
    datos = cargar()
    for i, e in enumerate(datos):
        if e["id"] == estudiante["id"]:
            datos[i] = estudiante
            guardar(datos)
            mostrar()
            limpiar()
            return
    messagebox.showerror("Error", "No se encontró ese ID")

def eliminar():
    codigo = entrada_id.get().strip()
    datos = cargar()
    nuevos = [e for e in datos if e["id"] != codigo]
    if len(datos) == len(nuevos):
        messagebox.showerror("Error", "No se encontró ese ID")
        return
    guardar(nuevos)
    mostrar()
    limpiar()

def seleccionar(evento):
    item = tabla.selection()
    if item:
        valores = tabla.item(item[0], "values")
        limpiar()
        entrada_id.insert(0, valores[0])
        entrada_nombre.insert(0, valores[1])
        entrada_programa.insert(0, valores[2])
        entrada_semestre.insert(0, valores[3])

botones = tk.Frame(ventana)
botones.pack()

tk.Button(botones, text="Create", width=12, command=crear).grid(row=0, column=0, padx=4)
tk.Button(botones, text="Read", width=12, command=mostrar).grid(row=0, column=1, padx=4)
tk.Button(botones, text="Update", width=12, command=actualizar).grid(row=0, column=2, padx=4)
tk.Button(botones, text="Delete", width=12, command=eliminar).grid(row=0, column=3, padx=4)
tk.Button(botones, text="Limpiar", width=12, command=limpiar).grid(row=0, column=4, padx=4)

tabla.bind("<<TreeviewSelect>>", seleccionar)
mostrar()
ventana.mainloop()