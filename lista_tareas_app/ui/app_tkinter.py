import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio

class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")
        self.servicio = TareaServicio()

        # Campo de entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", self.agregar_tarea_evento)  # Evento teclado

        # Botones
        tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea).pack(pady=5)
        tk.Button(root, text="Marcar Completada", command=self.marcar_completada).pack(pady=5)
        tk.Button(root, text="Eliminar", command=self.eliminar_tarea).pack(pady=5)

        # Lista de tareas
        self.listbox = tk.Listbox(root, width=50)
        self.listbox.pack(pady=10)
        self.listbox.bind("<Double-1>", self.marcar_completada_evento)  # Evento ratón opcional

    def agregar_tarea(self):
        descripcion = self.entry.get()
        if descripcion:
            tarea = self.servicio.agregar_tarea(descripcion)
            self.listbox.insert(tk.END, f"{tarea.id}. {tarea.descripcion}")
            self.entry.delete(0, tk.END)

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def marcar_completada(self):
        seleccion = self.listbox.curselection()
        if seleccion:
            index = seleccion[0]
            tarea = self.servicio.tareas[index]
            self.servicio.completar_tarea(tarea.id)
            self.listbox.delete(index)
            self.listbox.insert(index, f"{tarea.id}. [Hecho] {tarea.descripcion}")

    def marcar_completada_evento(self, event):
        self.marcar_completada()

    def eliminar_tarea(self):
        seleccion = self.listbox.curselection()
        if seleccion:
            index = seleccion[0]
            tarea = self.servicio.tareas[index]
            self.servicio.eliminar_tarea(tarea.id)
            self.listbox.delete(index)