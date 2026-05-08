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
# FUNCION PARA MOSTRAR INFORMACIÓN SENSOR
# ==========================================

def mostrar_sensor(nombre_sensor, proyectos):

    pregunta = f"""
Eres un ingeniero mecatrónico experto en sensores de temperatura.

Quiero una explicación MUY organizada y profesional del sensor {nombre_sensor}.

Usa EXACTAMENTE esta estructura:

========================================
🌡️ SENSOR {nombre_sensor}
========================================

📌 ¿Qué es?
(explicación)

📌 ¿Para qué sirve?
(explicación)

📌 Características técnicas
- característica 1
- característica 2
- etc

📌 Precisión del sensor
(explicación)

📌 Voltaje de funcionamiento
(explicación)

📌 Conexión con ESP32 y Arduino
(explicación)

📌 Componentes necesarios
(lista)

📌 Ventajas del sensor
(lista)

📌 Aplicaciones reales
(lista)

📌 Recomendación del Ingeniero IA
(mensaje motivador y profesional)

La respuesta debe verse:
- limpia
- organizada
- profesional
- fácil de leer
"""

    print("\n⏳ Analizando información del sensor...\n")

    respuesta = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=700,
        temperature=0.4,
        messages=[
            {
                "role": "user",
                "content": pregunta
            }
        ]
    )

    print(respuesta.content[0].text)

    # ==========================================
    # SUBMENÚ
    # ==========================================

    while True:

        print("\n================================================")
        print(f"😄 Perfecto, ya repasamos el sensor {nombre_sensor}.")
        print("Ahora permíteme ayudarte con lo siguiente:")
        print("================================================")

        print("1. Ver lista de proyectos")
        print("2. Volver al menú principal")
        print("3. Salir")

        sub_opcion = input("\n👉 Selecciona una opción: ")

        # ==========================================
        # PROYECTOS
        # ==========================================

        if sub_opcion == "1":

            while True:

                print(f"\n========== PROYECTOS {nombre_sensor} ==========")

                for i, proyecto in enumerate(proyectos, start=1):
                    print(f"{i}. {proyecto}")

                print(f"{len(proyectos)+1}. Volver")

                opcion_proyecto = input(
                    "\n👉 Selecciona un proyecto: "
                )

                # ==========================================
                # VOLVER
                # ==========================================

                if opcion_proyecto == str(len(proyectos)+1):

                    print("\n🔙 Regresando...")
                    break

                # ==========================================
                # VALIDAR OPCIÓN
                # ==========================================

                elif opcion_proyecto.isdigit():

                    indice = int(opcion_proyecto) - 1

                    if 0 <= indice < len(proyectos):

                        nombre_proyecto = proyectos[indice]

                        # ==========================================
                        # PROMPT DEL PROYECTO
                        # ==========================================

                        proyecto_prompt = f"""
Eres un ingeniero mecatrónico experto.

Explica BREVEMENTE el proyecto:
'{nombre_proyecto}' usando el sensor {nombre_sensor}.

Usa esta estructura:

========================================
🚀 PROYECTO CON {nombre_sensor}
========================================

📌 ¿En qué consiste?
(explicación corta)

📌 Materiales necesarios
(lista)

📌 Pines de conexión
(conexiones exactas)

📌 Código de programación recomendado

IMPORTANTE:
- generar SOLO código funcional
- compatible con Arduino IDE
- compatible con ESP32 o Arduino
- código completo
- incluir librerías necesarias
- NO explicar demasiado el código
- usar comentarios simples
- organizar bien el código

La respuesta debe verse:
- limpia
- profesional
- fácil de leer
"""

                        print("\n⏳ Generando proyecto...\n")

                        respuesta_proyecto = client.messages.create(
                            model="claude-haiku-4-5",
                            max_tokens=1200,
                            temperature=0.4,
                            messages=[
                                {
                                    "role": "user",
                                    "content": proyecto_prompt
                                }
                            ]
                        )

                        print(respuesta_proyecto.content[0].text)

                    else:

                        print("\n❌ Opción inválida.")

                else:

                    print("\n❌ Opción inválida.")

        # ==========================================
        # VOLVER MENÚ PRINCIPAL
        # ==========================================

        elif sub_opcion == "2":

            print("\n🔙 Regresando al menú principal...")
            break

        # ==========================================
        # SALIR
        # ==========================================

        elif sub_opcion == "3":

            confirmar = input(
                "\n⚠️ ¿Seguro que deseas salir? (si/no): "
            ).lower()

            if confirmar == "si":

                print("\n================================================")
                print("👋 Gracias por utilizar Mundo Mecatrónica IA")
                print("================================================")
                print("🔧 Sigue construyendo proyectos increíbles.")
                print("🚀 Nunca dejes de aprender ingeniería.")
                print("💙 ¡Hasta pronto futuro ingeniero!")

                exit()

            else:

                print("\n😄 Regresando al submenú.")

        else:

            print("\n❌ Opción inválida.")


# ==========================================
# PROYECTOS POR SENSOR
# ==========================================

proyectos_dht22 = [
    "Estación meteorológica",
    "Monitor de temperatura con LCD",
    "Sistema IoT con ESP32",
    "Alarma inteligente de temperatura",
    "Control automático de ventilación"
]

proyectos_lts120 = [
    "Control térmico industrial",
    "Monitoreo de maquinaria",
    "Sistema de protección térmica",
    "Panel de monitoreo industrial",
    "Sistema de refrigeración automático"
]

proyectos_lts150 = [
    "Control de hornos industriales",
    "Monitoreo térmico avanzado",
    "Sistema inteligente de calefacción",
    "Control automático de temperatura",
    "Supervisión térmica industrial"
]

proyectos_lts190 = [
    "Automatización térmica industrial",
    "Control inteligente de motores",
    "Sistema avanzado de monitoreo",
    "Protección térmica de equipos",
    "Control industrial con ESP32"
]

proyectos_lm35 = [
    "Termómetro digital",
    "Sistema de alarma térmica",
    "Monitor de temperatura Arduino",
    "Control automático de ventiladores",
    "Pantalla LCD con LM35"
]

# ==========================================
# BIENVENIDA
# ==========================================

print("======================================================")
print("🤖🔥 BIENVENIDO A MUNDO MECATRÓNICA IA 🔥🤖")
print("======================================================")
print("Hola futuro ingeniero 😄")
print("Soy tu asistente inteligente especializado")
print("en sensores de TEMPERATURA y automatización.")
print()
print("📚 Aquí podrás aprender:")
print("✅ Funcionamiento de sensores")
print("✅ Características técnicas")
print("✅ Conexiones electrónicas")
print("✅ Aplicaciones reales")
print("✅ Proyectos con Arduino y ESP32")
print()
print("🔧 Puedes revisar TODOS los sensores")
print("que desees durante la ejecución.")
print("📖 El agente te mostrará información")
print("completa de cada sensor seleccionado.\n")

# ==========================================
# DATOS DEL USUARIO
# ==========================================

nombre = input("👤 Ingresa tu nombre completo: ")
cedula = input("🪪 Ingresa tu número de cédula: ")
celular = input("📱 Ingresa tu número de celular: ")
institucion = input("🏫 Ingresa tu institución: ")

print("\n======================================================")
print(f"✅ Bienvenido {nombre} 😄")
print("Tus datos fueron registrados correctamente.")
print("🚀 Prepárate para explorar el mundo")
print("de los sensores de temperatura.")
print("======================================================")

# ==========================================
# MENÚ PRINCIPAL
# ==========================================

while True:

    print("\n================ MENÚ PRINCIPAL ================")

    print("1. Sensor DHT22")
    print("2. Sensor LTS120")
    print("3. Sensor LTS150")
    print("4. Sensor LTS190")
    print("5. Sensor LM35")
    print("6. Salir")

    print("\n💡 Puedes elegir varios sensores durante")
    print("la ejecución del programa.")
    print("📚 El agente mostrará información técnica")
    print("completa de cada sensor que selecciones.")
    print("🚀 Aprende, explora y crea proyectos increíbles.")

    opcion = input("\n👉 Selecciona una opción: ")

    # ==========================================
    # SENSOR DHT22
    # ==========================================

    if opcion == "1":

        mostrar_sensor(
            "DHT22",
            proyectos_dht22
        )

    # ==========================================
    # SENSOR LTS120
    # ==========================================

    elif opcion == "2":

        mostrar_sensor(
            "LTS120",
            proyectos_lts120
        )

    # ==========================================
    # SENSOR LTS150
    # ==========================================

    elif opcion == "3":

        mostrar_sensor(
            "LTS150",
            proyectos_lts150
        )

    # ==========================================
    # SENSOR LTS190
    # ==========================================

    elif opcion == "4":

        mostrar_sensor(
            "LTS190",
            proyectos_lts190
        )

    # ==========================================
    # SENSOR LM35
    # ==========================================

    elif opcion == "5":

        mostrar_sensor(
            "LM35",
            proyectos_lm35
        )

    # ==========================================
    # SALIR
    # ==========================================

    elif opcion == "6":

        confirmar = input(
            "\n⚠️ ¿Estás seguro que deseas salir de Mundo Mecatrónica IA? (si/no): "
        ).lower()

        if confirmar == "si":

            print("\n================================================")
            print("👋 Gracias por utilizar Mundo Mecatrónica IA")
            print("================================================")
            print("🔧 Fue un placer ayudarte a explorar")
            print("el mundo de los sensores de temperatura.")
            print()
            print("🚀 Nunca dejes de aprender, experimentar")
            print("y construir proyectos increíbles.")
            print()
            print("💙 ¡Hasta pronto futuro ingeniero!")

            break

        elif confirmar == "no":

            print("\n😄 ¡Excelente decisión!")
            print("🔧 Regresando al menú principal.")

        else:

            print("\n⚠️ Opción no válida.")

    # ==========================================
    # OPCIÓN INVÁLIDA
    # ==========================================

    else:

        print("\n❌ Opción inválida.")
        print("📚 Intenta nuevamente para seguir explorando sensores.")