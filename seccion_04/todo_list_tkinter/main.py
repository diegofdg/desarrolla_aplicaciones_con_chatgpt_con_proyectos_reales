import tkinter as tk
from tkinter import ttk, messagebox

class Tarea:
  def __init__(self, titulo):
    self.titulo = titulo
    self.completada = False

  def marcar_completada(self):
    self.completada = True

  def __str__(self):
    estado = "✔" if self.completada else "✘"
    return f"[{estado}] {self.titulo}"


class ListaDeTareas:
  def __init__(self):
    self.tareas = []

  def agregar_tarea(self, titulo):
    if not titulo:
      raise ValueError("La tarea no puede estar vacía")
    self.tareas.append(Tarea(titulo))

  def completar_tarea(self, indice):
    self.tareas[indice].marcar_completada()

  def eliminar_tarea(self, indice):
    self.tareas.pop(indice)

class TodoApp:
  def __init__(self, root):
      self.root = root
      self.root.title("📋 Lista de Tareas")
      self.root.geometry("400x550")
      self.root.resizable(False, False)

      self.lista = ListaDeTareas()

      self._crear_widgets()

  def _crear_widgets(self):
    frame = ttk.Frame(self.root, padding=20)
    frame.pack(fill="both", expand=True)

    # Título
    ttk.Label(
      frame,
      text="Lista de Tareas",
      font=("Segoe UI", 18, "bold")
    ).pack(pady=10)

    # Entrada
    self.entry_tarea = ttk.Entry(frame, width=30)
    self.entry_tarea.pack(pady=5)
    self.entry_tarea.focus()

    # Botón agregar
    ttk.Button(
      frame,
      text="Agregar tarea",
      command=self.agregar_tarea
    ).pack(pady=5)

    # Lista
    self.listbox = tk.Listbox(
      frame,
      height=12,
      font=("Segoe UI", 11)
    )
    self.listbox.pack(fill="both", expand=True, pady=10)

    # Botones
    botones = ttk.Frame(frame)
    botones.pack(pady=5)

    ttk.Button(
      botones,
      text="✔ Completar",
      command=self.completar_tarea
    ).grid(row=0, column=0, padx=5)

    ttk.Button(
      botones,
      text="🗑 Eliminar",
      command=self.eliminar_tarea
    ).grid(row=0, column=1, padx=5)

  def actualizar_lista(self):
    self.listbox.delete(0, tk.END)
    for tarea in self.lista.tareas:
      self.listbox.insert(tk.END, str(tarea))

  def agregar_tarea(self):
    titulo = self.entry_tarea.get().strip()
    try:
      self.lista.agregar_tarea(titulo)
      self.entry_tarea.delete(0, tk.END)
      self.actualizar_lista()
    except ValueError as e:
      messagebox.showerror("Error", str(e))

  def completar_tarea(self):
    try:
      indice = self.listbox.curselection()[0]
      self.lista.completar_tarea(indice)
      self.actualizar_lista()
    except IndexError:
      messagebox.showwarning(
        "Atención", "Seleccione una tarea"
      )

  def eliminar_tarea(self):
    try:
      indice = self.listbox.curselection()[0]
      self.lista.eliminar_tarea(indice)
      self.actualizar_lista()
    except IndexError:
      messagebox.showwarning(
        "Atención", "Seleccione una tarea"
      )


if __name__ == "__main__":
  root = tk.Tk()
  app = TodoApp(root)
  root.mainloop()
