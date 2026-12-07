import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

ARCHIVO = "estudiantes.csv"
estudiantes = []


# Cargar los datos guardados
def cargar_datos():
    if os.path.exists(ARCHIVO):
        try:
            with open(ARCHIVO, "r", newline="", encoding="utf-8") as archivo:
                lector = csv.DictReader(archivo)
                for fila in lector:
                    estudiantes.append({
                        "id": fila["id"],
                        "nombre": fila["nombre"],
                        "asignatura": fila["asignatura"],
                        "nota1": float(fila["nota1"]),
                        "nota2": float(fila["nota2"]),
                        "nota3": float(fila["nota3"])
                    })
        except (ValueError, KeyError):
            messagebox.showerror(
                "Error",
                "No se pudieron cargar algunos datos del archivo."
            )


# Guardar los datos
def guardar_datos():
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as archivo:
        campos = ["id", "nombre", "asignatura", "nota1", "nota2", "nota3"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(estudiantes)


# Calcular promedio
def calcular_promedio(estudiante):
    return (
        estudiante["nota1"] +
        estudiante["nota2"] +
        estudiante["nota3"]
    ) / 3


# Actualizar la tabla
def actualizar_tabla():
    for elemento in tabla.get_children():
        tabla.delete(elemento)

    for estudiante in estudiantes:
        promedio = calcular_promedio(estudiante)

        if promedio >= 71:
            estado = "Aprobado"
        else:
            estado = "Reprobado"

        tabla.insert("", "end", values=(
            estudiante["id"],
            estudiante["nombre"],
            estudiante["asignatura"],
            estudiante["nota1"],
            estudiante["nota2"],
            estudiante["nota3"],
            round(promedio, 2),
            estado
        ))


# Registrar estudiante
def registrar_estudiante():
    identificacion = entrada_id.get().strip()
    nombre = entrada_nombre.get().strip()
    asignatura = entrada_asignatura.get().strip()

    if not identificacion or not nombre or not asignatura:
        messagebox.showwarning(
            "Campos vacíos",
            "Complete todos los campos."
        )
        return

    if any(e["id"] == identificacion for e in estudiantes):
        messagebox.showwarning(
            "Identificación repetida",
            "Ya existe un estudiante con esa identificación."
        )
        return

    try:
        nota1 = float(entrada_nota1.get().replace(",", "."))
        nota2 = float(entrada_nota2.get().replace(",", "."))
        nota3 = float(entrada_nota3.get().replace(",", "."))

        if not all(0 <= nota <= 100 for nota in (nota1, nota2, nota3)):
            messagebox.showwarning(
                "Notas inválidas",
                "Las calificaciones deben estar entre 0 y 100."
            )
            return

    except ValueError:
        messagebox.showwarning(
            "Error",
            "Ingrese calificaciones numéricas válidas."
        )
        return

    estudiante = {
        "id": identificacion,
        "nombre": nombre,
        "asignatura": asignatura,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3
    }

    estudiantes.append(estudiante)
    guardar_datos()
    actualizar_tabla()
    limpiar_campos()

    messagebox.showinfo(
        "Registro exitoso",
        "El estudiante fue registrado correctamente."
    )


# Limpiar campos
def limpiar_campos():
    entrada_id.delete(0, tk.END)
    entrada_nombre.delete(0, tk.END)
    entrada_asignatura.delete(0, tk.END)
    entrada_nota1.delete(0, tk.END)
    entrada_nota2.delete(0, tk.END)
    entrada_nota3.delete(0, tk.END)


# Eliminar estudiante seleccionado
def eliminar_estudiante():
    seleccionado = tabla.selection()

    if not seleccionado:
        messagebox.showwarning(
            "Atención",
            "Seleccione un estudiante de la tabla."
        )
        return

    confirmar = messagebox.askyesno(
        "Confirmar",
        "¿Desea eliminar este registro?"
    )

    if confirmar:
        valores = tabla.item(seleccionado[0], "values")
        identificacion = str(valores[0])

        estudiantes[:] = [
            e for e in estudiantes if e["id"] != identificacion
        ]

        guardar_datos()
        actualizar_tabla()

        messagebox.showinfo(
            "Eliminado",
            "El registro fue eliminado."
        )


# Buscar estudiante
def buscar_estudiante():
    busqueda = entrada_busqueda.get().strip().lower()

    for elemento in tabla.get_children():
        tabla.delete(elemento)

    encontrados = 0

    for estudiante in estudiantes:
        if (
            busqueda in estudiante["nombre"].lower()
            or busqueda in estudiante["id"].lower()
        ):
            promedio = calcular_promedio(estudiante)
            estado = "Aprobado" if promedio >= 71 else "Reprobado"

            tabla.insert("", "end", values=(
                estudiante["id"],
                estudiante["nombre"],
                estudiante["asignatura"],
                estudiante["nota1"],
                estudiante["nota2"],
                estudiante["nota3"],
                round(promedio, 2),
                estado
            ))
            encontrados += 1

    if encontrados == 0:
        messagebox.showinfo(
            "Búsqueda",
            "No se encontraron estudiantes."
        )


# Mostrar todos los estudiantes
def mostrar_todos():
    entrada_busqueda.delete(0, tk.END)
    actualizar_tabla()


# Crear ventana principal
ventana = tk.Tk()
ventana.title("EduNotas - Sistema de Gestión de Notas")
ventana.geometry("1050x650")
ventana.config(bg="#eaf2f8")
ventana.resizable(True, True)

# Título
titulo = tk.Label(
    ventana,
    text="SISTEMA DE GESTIÓN DE NOTAS - EDUNOTAS",
    font=("Arial", 19, "bold"),
    bg="#1f618d",
    fg="white",
    pady=15
)
titulo.pack(fill="x")

# Formulario
marco = tk.LabelFrame(
    ventana,
    text="Datos del estudiante",
    font=("Arial", 12, "bold"),
    bg="#eaf2f8",
    padx=15,
    pady=10
)
marco.pack(fill="x", padx=20, pady=15)

# Primera fila
tk.Label(marco, text="Identificación:", bg="#eaf2f8").grid(
    row=0, column=0, padx=5, pady=7, sticky="w"
)
entrada_id = tk.Entry(marco, width=20)
entrada_id.grid(row=0, column=1, padx=5, pady=7)

tk.Label(marco, text="Nombre:", bg="#eaf2f8").grid(
    row=0, column=2, padx=5, pady=7, sticky="w"
)
entrada_nombre = tk.Entry(marco, width=25)
entrada_nombre.grid(row=0, column=3, padx=5, pady=7)

tk.Label(marco, text="Asignatura:", bg="#eaf2f8").grid(
    row=0, column=4, padx=5, pady=7, sticky="w"
)
entrada_asignatura = tk.Entry(marco, width=20)
entrada_asignatura.grid(row=0, column=5, padx=5, pady=7)

# Segunda fila
tk.Label(marco, text="Nota 1:", bg="#eaf2f8").grid(
    row=1, column=0, padx=5, pady=7, sticky="w"
)
entrada_nota1 = tk.Entry(marco, width=20)
entrada_nota1.grid(row=1, column=1, padx=5, pady=7)

tk.Label(marco, text="Nota 2:", bg="#eaf2f8").grid(
    row=1, column=2, padx=5, pady=7, sticky="w"
)
entrada_nota2 = tk.Entry(marco, width=25)
entrada_nota2.grid(row=1, column=3, padx=5, pady=7)

tk.Label(marco, text="Nota 3:", bg="#eaf2f8").grid(
    row=1, column=4, padx=5, pady=7, sticky="w"
)
entrada_nota3 = tk.Entry(marco, width=20)
entrada_nota3.grid(row=1, column=5, padx=5, pady=7)

# Botones
marco_botones = tk.Frame(ventana, bg="#eaf2f8")
marco_botones.pack(pady=5)

tk.Button(
    marco_botones,
    text="Registrar estudiante",
    command=registrar_estudiante,
    bg="#2874a6",
    fg="white",
    padx=12
).grid(row=0, column=0, padx=6)

tk.Button(
    marco_botones,
    text="Eliminar seleccionado",
    command=eliminar_estudiante,
    bg="#c0392b",
    fg="white",
    padx=12
).grid(row=0, column=1, padx=6)

tk.Button(
    marco_botones,
    text="Limpiar campos",
    command=limpiar_campos,
    bg="#7f8c8d",
    fg="white",
    padx=12
).grid(row=0, column=2, padx=6)

# Búsqueda
marco_busqueda = tk.Frame(ventana, bg="#eaf2f8")
marco_busqueda.pack(pady=10)

tk.Label(
    marco_busqueda,
    text="Buscar por nombre o identificación:",
    bg="#eaf2f8"
).grid(row=0, column=0, padx=5)

entrada_busqueda = tk.Entry(marco_busqueda, width=25)
entrada_busqueda.grid(row=0, column=1, padx=5)

tk.Button(
    marco_busqueda,
    text="Buscar",
    command=buscar_estudiante,
    bg="#148f77",
    fg="white"
).grid(row=0, column=2, padx=5)

tk.Button(
    marco_busqueda,
    text="Mostrar todos",
    command=mostrar_todos,
    bg="#5d6d7e",
    fg="white"
).grid(row=0, column=3, padx=5)

# Tabla de estudiantes
marco_tabla = tk.Frame(ventana)
marco_tabla.pack(fill="both", expand=True, padx=20, pady=10)

columnas = (
    "ID", "Nombre", "Asignatura",
    "Nota 1", "Nota 2", "Nota 3",
    "Promedio", "Estado"
)

tabla = ttk.Treeview(
    marco_tabla,
    columns=columnas,
    show="headings"
)

for columna in columnas:
    tabla.heading(columna, text=columna)
    tabla.column(columna, width=115, anchor="center")

tabla.pack(fill="both", expand=True)

# Pie de ventana
pie = tk.Label(
    ventana,
    text="EduNotas | Sistema académico desarrollado en Python y Tkinter",
    bg="#1f618d",
    fg="white",
    pady=8
)
pie.pack(fill="x")

# Cargar datos al iniciar
cargar_datos()
actualizar_tabla()

# Mantener abierta la ventana
ventana.mainloop()
