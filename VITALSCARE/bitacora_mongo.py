# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: bitacora_mongo.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Registro y consulta de eventos clínicos en MongoDB
# =============================================================

from conexion_db import conectar_mongodb
from validaciones import validar_no_vacio, validar_fecha
from datetime import datetime
import uuid

COLECCION = "Eventos_tele"

# ── Registrar evento clínico ──────────────────────────────────
def registrar_evento(nombre_medico):
    print("\n--- Registrar Evento en Bitácora Clínica ---")
    try:
        id_paciente  = validar_no_vacio(input("ID del paciente (cédula): "), "ID paciente")
        fecha        = validar_fecha(input("Fecha del evento (YYYY-MM-DD): "))
        tipo_evento  = validar_no_vacio(input("Tipo de evento (ej. Taquicardia Ventricular): "), "Tipo evento")
        descripcion  = validar_no_vacio(input("Descripción clínica: "), "Descripción")
        etiquetas_str= input("Etiquetas separadas por coma (ej. arritmia,DAI): ")
        etiquetas    = [e.strip() for e in etiquetas_str.split(",") if e.strip()]

        ruta_ecg     = input("Ruta del archivo ECG (Enter para omitir): ").strip()
        tipo_archivo = ""
        if ruta_ecg:
            tipo_archivo = input("Tipo de archivo (imagen_grafica / pdf / señal_csv): ").strip()

        energia_j    = input("Energía entregada en joules (0 si no hubo choque): ").strip()
        duracion_s   = input("Duración del evento en segundos: ").strip()

        try:
            energia_j = float(energia_j)
            duracion_s= float(duracion_s)
        except ValueError:
            energia_j = 0.0
            duracion_s = 0.0

        id_evento = "evt_" + str(uuid.uuid4())[:6].upper()

        documento = {
            "id_evento"          : id_evento,
            "id_paciente"        : id_paciente,
            "medico_registrador" : nombre_medico,
            "fecha_registro"     : fecha,
            "fecha_creacion_doc" : datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "tipo_evento"        : tipo_evento,
            "descripcion_clinica": descripcion,
            "etiquetas"          : etiquetas,
            "metricas_choque"    : {
                "energia_entregada_joules": energia_j,
                "duracion_segundos"       : duracion_s
            },
            "archivos_adjuntos"  : {
                "ruta_ecg"   : ruta_ecg if ruta_ecg else None,
                "tipo_archivo": tipo_archivo if tipo_archivo else None
            }
        }

        db = conectar_mongodb()
        db[COLECCION].insert_one(documento)
        print(f"✔ Evento '{id_evento}' registrado correctamente en la bitácora.")

    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al registrar evento: {e}")

# ── Consultar eventos de un paciente ─────────────────────────
def consultar_eventos_paciente():
    print("\n--- Consultar Bitácora por Paciente ---")
    try:
        id_paciente = validar_no_vacio(input("ID del paciente: "), "ID paciente")
        db = conectar_mongodb()
        eventos = list(db[COLECCION].find(
            {"id_paciente": id_paciente},
            {"_id": 0}
        ).sort("fecha_registro", -1))

        if not eventos:
            print("No se encontraron eventos para ese paciente.")
        else:
            print(f"\nEventos registrados para paciente {id_paciente}:")
            print("-" * 60)
            for ev in eventos:
                print(f"[{ev['fecha_registro']}] {ev['id_evento']} - {ev['tipo_evento']}")
                print(f"  Descripción: {ev['descripcion_clinica'][:80]}...")
                print(f"  Etiquetas: {', '.join(ev.get('etiquetas', []))}")
                print()
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al consultar: {e}")

# ── Buscar por tipo de evento o palabra clave ─────────────────
def buscar_por_tipo_o_etiqueta():
    print("\n--- Buscar en Bitácora por Tipo de Evento o Etiqueta ---")
    try:
        termino = validar_no_vacio(input("Término a buscar: "), "Término")
        db = conectar_mongodb()
        eventos = list(db[COLECCION].find(
            {
                "$or": [
                    {"tipo_evento"        : {"$regex": termino, "$options": "i"}},
                    {"etiquetas"          : {"$regex": termino, "$options": "i"}},
                    {"descripcion_clinica": {"$regex": termino, "$options": "i"}}
                ]
            },
            {"_id": 0}
        ))

        if not eventos:
            print(f"No se encontraron eventos con el término '{termino}'.")
        else:
            print(f"\nResultados para '{termino}':")
            for ev in eventos:
                print(f"  [{ev['fecha_registro']}] Paciente: {ev['id_paciente']} | "
                      f"{ev['tipo_evento']} | ID: {ev['id_evento']}")
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al buscar: {e}")

# ── Agregar nota clínica a evento existente ───────────────────
def agregar_nota_clinica():
    print("\n--- Agregar Nota a Evento Existente ---")
    try:
        id_evento = validar_no_vacio(input("ID del evento: "), "ID evento")
        nota      = validar_no_vacio(input("Nota clínica adicional: "), "Nota")

        db = conectar_mongodb()
        resultado = db[COLECCION].update_one(
            {"id_evento": id_evento},
            {"$push": {"notas_adicionales": {
                "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "nota" : nota
            }}}
        )
        if resultado.matched_count == 0:
            print("No se encontró el evento con ese ID.")
        else:
            print("✔ Nota agregada correctamente.")
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al agregar nota: {e}")

# ── Menú de bitácora ──────────────────────────────────────────
def menu_bitacora(nombre_medico):
    while True:
        print("\n=== Bitácora Clínica (MongoDB) ===")
        print("1. Registrar nuevo evento clínico")
        print("2. Consultar eventos de un paciente")
        print("3. Buscar por tipo de evento o etiqueta")
        print("4. Agregar nota a evento existente")
        print("5. Volver")
        opcion = input("Opción: ").strip()

        if opcion == "1":
            registrar_evento(nombre_medico)
        elif opcion == "2":
            consultar_eventos_paciente()
        elif opcion == "3":
            buscar_por_tipo_o_etiqueta()
        elif opcion == "4":
            agregar_nota_clinica()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

def buscar_palabra_clave():

    palabra = input("Palabra clave: ")

    db = conectar_mongodb()

    resultados = db[COLECCION].find(
        {
            "descripcion_clinica":
            {
                "$regex": palabra,
                "$options": "i"
            }
        }
    )

    for doc in resultados:

        print("-"*50)
        print(doc["id_evento"])
        print(doc["tipo_evento"])
        print(doc["descripcion_clinica"])