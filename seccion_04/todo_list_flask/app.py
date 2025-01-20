from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# ======================
# MODELOS 
# ======================

class Tarea:
  def __init__(self, titulo):
    self.titulo = titulo
    self.completada = False

  def marcar_completada(self):
    self.completada = True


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


# instancia global
lista = ListaDeTareas()


# ======================
# RUTAS
# ======================

@app.route("/")
def index():
  return render_template("index.html", tareas=lista.tareas)


@app.route("/agregar", methods=["POST"])
def agregar():
  titulo = request.form.get("titulo", "").strip()

  try:
    lista.agregar_tarea(titulo)
  except ValueError:
    pass

  return redirect(url_for("index"))


@app.route("/completar/<int:indice>")
def completar(indice):
  lista.completar_tarea(indice)
  return redirect(url_for("index"))


@app.route("/eliminar/<int:indice>")
def eliminar(indice):
  lista.eliminar_tarea(indice)
  return redirect(url_for("index"))


if __name__ == "__main__":
  app.run(debug=True)
