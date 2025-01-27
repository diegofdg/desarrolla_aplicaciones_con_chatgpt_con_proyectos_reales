import os
from dotenv import load_dotenv
from flask import Flask, render_template
from flask_socketio import SocketIO, emit
from openai import OpenAI
from models import SessionLocal, Mensaje

load_dotenv()

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/")
def index():
  return render_template("index.html")


@socketio.on("mensaje_usuario")
def manejar_mensaje(data):

  texto = data["mensaje"]

  db = SessionLocal()

  db.add(Mensaje(rol="user", contenido=texto))
  db.commit()

  historial = db.query(Mensaje).all()

  contexto = [
    {"role": m.rol, "content": m.contenido}
    for m in historial
  ]

  respuesta_completa = ""

  # 👇 API MODERNA RESPONSES STREAM
  with client.responses.stream(
    model="gpt-4o-mini",
    input=contexto,
  ) as stream:

    for event in stream:

      if event.type == "response.output_text.delta":

        token = event.delta
        respuesta_completa += token

        emit("stream_respuesta", {"token": token})

  db.add(Mensaje(
    rol="assistant",
    contenido=respuesta_completa
  ))

  db.commit()

  emit("fin_respuesta")


if __name__ == "__main__":
  socketio.run(app, debug=True)
