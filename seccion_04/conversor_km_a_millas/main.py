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
root.configure(bg="#0f0f0f")

# Estilos
style = ttk.Style(root)
style.theme_use("clam")

style.configure(
  "Title.TLabel",
  font=("Segoe UI", 20, "bold"),
  background="#0f0f0f",
  foreground="#00e676"
)

style.configure(
  "Label.TLabel",
  font=("Segoe UI", 11),
  background="#0f0f0f",
  foreground="#cccccc"
)

style.configure(
  "Convert.TButton",
  font=("Segoe UI", 12, "bold"),
  foreground="#0f0f0f",
  background="#00e676",
  padding=(20, 10),
  borderwidth=0,
  focusthickness=0
)

style.map(
  "Convert.TButton",
  background=[
    ("active", "#00c853"),
    ("pressed", "#00b248")
  ]
)

style.configure(
  "Result.TEntry",
  font=("Segoe UI", 12),
  fieldbackground="#1c1c1c",
  foreground="#00e676",
  borderwidth=0
)

style.configure(
  "TEntry",
  fieldbackground="#1c1c1c",
  foreground="white",
  borderwidth=0,
  padding=6
)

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
).pack(pady=(0, 25))

# Input
ttk.Label(
  frame,
  text="Kilómetros",
  style="Label.TLabel"
).pack()

entry_km = ttk.Entry(frame, width=26, justify="center")
entry_km.pack(pady=10)

# Botón
ttk.Button(
  frame,
  text="Convertir a Millas",
  command=convertir,
  style="Convert.TButton"
).pack(pady=25)

# Resultado
ttk.Entry(
  frame,
  textvariable=resultado_var,
  state="readonly",
  width=26,
  justify="center",
  style="Result.TEntry"
).pack(pady=10)

entry_km.focus()
root.mainloop()
