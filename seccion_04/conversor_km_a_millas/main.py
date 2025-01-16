import tkinter as tk
from tkinter import ttk, messagebox

def convertir():
  try:
    km = float(entry_km.get())
    millas = km * 0.621371

    messagebox.showinfo(
      "Resultado",
      f"{km:.2f} kilómetros equivalen a\n{millas:.2f} millas"
    )

    resultado_var.set(f"{millas:.2f} millas")

  except ValueError:
    messagebox.showerror("Error", "Ingresá un número válido")


# Ventana
root = tk.Tk()
root.title("Conversor de Unidades")
root.geometry("400x400")
root.resizable(False, False)
root.configure(bg="#f4f6fb")

# Estilos
style = ttk.Style(root)
style.theme_use("clam")

style.configure("Title.TLabel",
                font=("Segoe UI", 20, "bold"),
                background="#f4f6fb",
                foreground="#2c2c2c")

style.configure("Label.TLabel",
                font=("Segoe UI", 11),
                background="#f4f6fb",
                foreground="#555")

style.configure("Convert.TButton",
                font=("Segoe UI", 12, "bold"),
                foreground="white",
                background="#4f6df5",
                padding=12)

style.map("Convert.TButton",
          background=[("active", "#3d5be0")])

style.configure("Result.TEntry",
                font=("Segoe UI", 12))

# Variables
resultado_var = tk.StringVar()

# Contenedor centrado
frame = ttk.Frame(root)
frame.place(relx=0.5, rely=0.5, anchor="center")

# Título
ttk.Label(
  frame,
  text="Conversor de Unidades",
  style="Title.TLabel"
).pack(pady=(0, 20))

# Input
ttk.Label(
  frame,
  text="Kilómetros",
  style="Label.TLabel"
).pack(anchor="center")

entry_km = ttk.Entry(frame, width=26, justify="center")
entry_km.pack(pady=8)

# Botón
ttk.Button(
  frame,
  text="Convertir a Millas",
  command=convertir,
  style="Convert.TButton"
).pack(pady=20)

# Resultado
ttk.Entry(
  frame,
  textvariable=resultado_var,
  state="readonly",
  width=26,
  justify="center",
  style="Result.TEntry"
).pack(pady=5)

entry_km.focus()
root.mainloop()