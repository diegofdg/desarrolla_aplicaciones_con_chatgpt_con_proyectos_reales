import string
import random
import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox


class PasswordGenerator:
  def __init__(self, master):
    self.master = master
    self.master.title("Generador de Contraseñas")
    self.master.geometry("400x300")
    self.master.resizable(False, False)

    self.password_var = tk.StringVar()
    self.specials_var = tk.BooleanVar(value=True)

    # Estilos
    style = ttk.Style()
    style.configure("Custom.TLabel", foreground="white", background="#3f51b5")
    style.configure("Custom.TCheckbutton", background="#3f51b5", foreground="white")
    style.configure("Custom.TButton", padding=6)

    self.master.configure(bg="#3f51b5")

    ttk.Label(
      master,
      text="Longitud de la contraseña",
      style="Custom.TLabel"
    ).pack(pady=5)

    self.length_entry = ttk.Entry(master, width=10)
    self.length_entry.insert(0, "12")
    self.length_entry.pack()

    ttk.Checkbutton(
      master,
      text="Incluir caracteres especiales",
      variable=self.specials_var,
      style="Custom.TCheckbutton"
    ).pack(pady=10)

    ttk.Button(
      master,
      text="Generar contraseña",
      command=self.generate_password,
      style="Custom.TButton"
    ).pack(pady=10)

    ttk.Label(
      master,
      text="Contraseña generada",
      style="Custom.TLabel"
    ).pack(pady=5)

    self.password_display = ttk.Entry(
      master,
      textvariable=self.password_var,
      state="readonly",
      width=35
    )
    self.password_display.pack(pady=5)

    self.master.bind("<Button-3>", self.copy_password)

  def generate_password(self):
    try:
      length = int(self.length_entry.get())
      if length <= 0:
          raise ValueError

      chars = string.ascii_letters + string.digits
      if self.specials_var.get():
          chars += string.punctuation

      password = "".join(random.choice(chars) for _ in range(length))
      self.password_var.set(password)

    except ValueError:
      messagebox.showerror("Error", "Ingresá una longitud válida")

  def copy_password(self, event=None):
    if not self.password_var.get():
      return
    self.master.clipboard_clear()
    self.master.clipboard_append(self.password_var.get())
    messagebox.showinfo("Copiado", "Contraseña copiada al portapapeles")

def main():
  root = tk.Tk()
  PasswordGenerator(root)
  root.mainloop()


if __name__ == "__main__":
  main()
