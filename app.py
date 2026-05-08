from flask import Flask, render_template, request, session
from anthropic import Anthropic
from dotenv import load_dotenv
import os
import warnings

warnings.filterwarnings("ignore")

# ==========================================
# CARGAR API KEY
# ==========================================

load_dotenv()

api_key = os.getenv("ANTHROPIC_API_KEY")

# ==========================================
# CONECTAR CON CLAUDE
# ==========================================

client = Anthropic(api_key=api_key)

# ==========================================
# FLASK
# ==========================================

app = Flask(__name__)
app.secret_key = "mecatronica_ia"

# ==========================================
# PROYECTOS POR SENSOR
# ==========================================

proyectos = {

    "DHT22": [
        "Estación meteorológica",
        "Monitor de temperatura con LCD",
        "Sistema IoT con ESP32",
        "Alarma inteligente de temperatura",
        "Control automático de ventilación"
    ],

    "LTS120": [
        "Control térmico industrial",
        "Monitoreo de maquinaria",
        "Sistema de protección térmica",
        "Panel de monitoreo industrial",
        "Sistema de refrigeración automático"
    ],

    "LTS150": [
        "Control de hornos industriales",
        "Monitoreo térmico avanzado",
        "Sistema inteligente de calefacción",
        "Control automático de temperatura",
        "Supervisión térmica industrial"
    ],

    "LTS190": [
        "Automatización térmica industrial",
        "Control inteligente de motores",
        "Sistema avanzado de monitoreo",
        "Protección térmica de equipos",
        "Control industrial con ESP32"
    ],

    "LM35": [
        "Termómetro digital",
        "Sistema de alarma térmica",
        "Monitor de temperatura Arduino",
        "Control automático de ventiladores",
        "Pantalla LCD con LM35"
    ]
}

# ==========================================
# GENERAR INFORMACIÓN SENSOR
# ==========================================

def generar_info_sensor(sensor):

    pregunta = f"""
Eres un ingeniero mecatrónico experto.

Explica COMPLETAMENTE el sensor {sensor}.

Usa esta estructura:

========================================
🌡️ SENSOR {sensor}
========================================

📌 ¿Qué es?
📌 ¿Para qué sirve?
📌 Características técnicas
📌 Voltaje
📌 Ventajas
📌 Aplicaciones reales
📌 Recomendación del Ingeniero IA

La respuesta debe verse:
- profesional
- organizada
- técnica
- contundente
"""

    respuesta = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1000,
        temperature=0.4,
        messages=[
            {
                "role": "user",
                "content": pregunta
            }
        ]
    )

    return respuesta.content[0].text

# ==========================================
# GENERAR PROYECTO
# ==========================================

def generar_proyecto(sensor, proyecto):

    prompt = f"""
Eres un ingeniero mecatrónico experto.

Explica COMPLETAMENTE el proyecto:
'{proyecto}' usando el sensor {sensor}.

Usa EXACTAMENTE esta estructura:

========================================
🚀 PROYECTO CON {sensor}
========================================

📌 ¿En qué consiste?
(explicación)

📌 Funcionamiento general
(explicación)

📌 Materiales necesarios
(lista)

📌 Pines de conexión
(detallar conexiones)

📌 Recomendaciones técnicas
(explicación)

📌 Código recomendado

IMPORTANTE:
- generar SOLO código funcional
- compatible con Arduino IDE
- compatible con ESP32
- incluir librerías necesarias
- NO explicar demasiado el código
"""

    respuesta = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1500,
        temperature=0.4,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return respuesta.content[0].text

# ==========================================
# RUTA PRINCIPAL
# ==========================================

@app.route("/", methods=["GET", "POST"])

def index():

    pantalla = session.get("pantalla", "inicio")

    resultado = ""
    sensor_actual = session.get("sensor_actual", "DHT22")

    if request.method == "POST":

        accion = request.form.get("accion")

        # ==========================================
        # GUARDAR DATOS
        # ==========================================

        if accion == "guardar_datos":

            session["nombre"] = request.form.get("nombre")
            session["cedula"] = request.form.get("cedula")
            session["telefono"] = request.form.get("telefono")
            session["institucion"] = request.form.get("institucion")

            pantalla = "menu"
            session["pantalla"] = pantalla

        # ==========================================
        # VER SENSOR
        # ==========================================

        elif accion == "ver_sensor":

            sensor_actual = request.form.get("sensor")

            session["sensor_actual"] = sensor_actual

            resultado = generar_info_sensor(sensor_actual)

            pantalla = "sensor"

            session["pantalla"] = pantalla

        # ==========================================
        # VER PROYECTO
        # ==========================================

        elif accion == "ver_proyecto":

            proyecto = request.form.get("proyecto")

            resultado = generar_proyecto(
                sensor_actual,
                proyecto
            )

            pantalla = "proyecto"

            session["pantalla"] = pantalla

        # ==========================================
        # VOLVER
        # ==========================================

        elif accion == "volver":

            pantalla = "menu"

            session["pantalla"] = pantalla

        # ==========================================
        # SALIR
        # ==========================================

        elif accion == "salir":

            pantalla = "salir"

            session["pantalla"] = pantalla

        # ==========================================
        # CONTINUAR
        # ==========================================

        elif accion == "continuar":

            opcion = request.form.get("continuar")

            if opcion == "si":

                pantalla = "menu"

            else:

                pantalla = "despedida"

            session["pantalla"] = pantalla

    return render_template(
        "index.html",
        proyectos=proyectos,
        resultado=resultado,
        pantalla=pantalla,
        sensor_actual=sensor_actual
    )

# ==========================================
# EJECUTAR
# ==========================================

if __name__ == "__main__":

    print("\n======================================")
    print("🚀 MUNDO MECATRÓNICA IA")
    print("======================================")
    print("🌐 http://127.0.0.1:5000")
    print("======================================\n")

    app.run(debug=True)