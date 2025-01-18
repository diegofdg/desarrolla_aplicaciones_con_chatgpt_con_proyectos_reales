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
    if titulo:
      self.tareas.append(Tarea(titulo))
      print("✅ Tarea agregada")
    else:
      print("❌ La tarea no puede estar vacía")

  def mostrar_tareas(self):
    if not self.tareas:
      print("📭 No hay tareas")
      return

    print("\n📝 TAREAS:")
    for i, tarea in enumerate(self.tareas, start=1):
      print(f"{i}. {tarea}")

  def completar_tarea(self, indice):
    try:
      self.tareas[indice].marcar_completada()
      print("🎉 Tarea completada")
    except IndexError:
      print("❌ Número inválido")

  def eliminar_tarea(self, indice):
    try:
      tarea = self.tareas.pop(indice)
      print(f"🗑️ Tarea '{tarea.titulo}' eliminada")
    except IndexError:
      print("❌ Número inválido")

class TodoApp:
  def __init__(self):
    self.lista = ListaDeTareas()

  def mostrar_menu(self):
    print("\n📋 LISTA DE TAREAS")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")

  def ejecutar(self):
    while True:
      self.mostrar_menu()
      opcion = input("Seleccione una opción: ")

      if opcion == "1":
        titulo = input("Ingrese la descripción de la tarea: ").strip()
        self.lista.agregar_tarea(titulo)

      elif opcion == "2":
        self.lista.mostrar_tareas()
      elif opcion == "3":
        self.lista.mostrar_tareas()
        try:
          indice = int(input("Número de tarea a completar: ")) - 1
          self.lista.completar_tarea(indice)
        except ValueError:
          print("❌ Ingrese un número válido")

      elif opcion == "4":
        self.lista.mostrar_tareas()
        try:
          indice = int(input("Número de tarea a eliminar: ")) - 1
          self.lista.eliminar_tarea(indice)
        except ValueError:
          print("❌ Ingrese un número válido")

      elif opcion == "5":
        print("👋 ¡Hasta luego!")
        break

      else:
        print("❌ Opción inválida")


if __name__ == "__main__":
  app = TodoApp()
  app.ejecutar()