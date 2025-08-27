from flask import Flask, request
import requests
import os

app = Flask(__name__)

# Variables de entorno en Render
TOKEN = os.environ.get("8230997341:AAHqWVBF3vfkDiPXFGKPydzYDjjgxIx-QgU")        # Tu token de Telegram
CHAT_ID = os.environ.get("EgSociety_bot")    # Tu chat ID

# Mensaje de alerta específico
MENSAJE_ALERTA = (
    "⚠️ ALERTA DE SEGURIDAD ⚠️\n"
    "Se ha detectado actividad sospechosa en este dispositivo.\n"
    "Tu actividad está siendo rastreada en este momento.\n"
    "Si no reconoces esta acción, desconéctate de la red de inmediato y revisa la seguridad de tu sistema."
)

# Función para enviar mensaje a Telegram
def enviar_alerta(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {"chat_id": CHAT_ID, "text": mensaje}
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print("Error al enviar alerta:", e)

# Endpoint para recibir alertas
@app.route("/alerta", methods=["POST"])
def alerta():
    # Siempre enviará el mensaje de seguridad
    enviar_alerta(MENSAJE_ALERTA)
    return {"status": "ok"}, 200

# Página principal (opcional)
@app.route("/")
def index():
    return "Bot de Telegram activo ✅"

# Ejecutar app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
