# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: gestion_telemetria.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Registro y consulta de telemetrías clínicas en MySQL
# =============================================================

from conexion_db import conectar_mysql
from validaciones import validar_entero, validar_decimal, validar_fecha, validar_hora, validar_no_vacio
from alertas import analizar_telemetria

# ── Registrar nueva telemetría ────────────────────────────────
def registrar_telemetria(id_medico):
    print("\n--- Registrar Telemetría Clínica ---")
    con = None
    try:
        id_dispositivo    = validar_no_vacio(input("ID del dispositivo: "), "ID dispositivo")
        id_paciente       = validar_no_vacio(input("ID del paciente (cédula): "), "ID paciente")
        fecha             = validar_fecha(input("Fecha (YYYY-MM-DD): "))
        hora              = validar_hora("Hora (HH:MM): ")
        bateria           = validar_decimal(input("Batería restante (%): "),  "Batería",     0, 100)
        impedancia        = validar_decimal(input("Impedancia electrodos (Ω): "), "Impedancia", 0, 3000)
        frecuencia_cardiaca    = validar_entero(input("Frecuencia cardíaca (bpm): "), "Frec. cardíaca", 10, 300)
        hrv             = validar_decimal(input("HRV - variabilidad cardíaca (ms): "), "HRV", 0, 500)
        actividad_fisica   = validar_decimal(input("Horas de actividad física diaria: "), "Horas actividad", 0, 24)
        spo2              = validar_decimal(input("Saturación de oxígeno SpO2 (%): "), "SpO2", 50, 100)
        presion_sistolica = validar_entero(input("Presión sistólica (mmHg): "), "Presión sistólica", 50, 250)
        presion_diastolica= validar_entero(input("Presión diastólica (mmHg): "), "Presión diastólica", 30, 150)
        temperatura     = validar_decimal(input("Temperatura corporal (°C): "), "Temperatura", 30, 45)

        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("""
            INSERT INTO Telemetrias (
                id_medico, id_dispositivo, id_paciente, fecha_registro, hora_registro,
                bateria, impedancia, frecuencia_cardiaca, hrv,
                actividad_fisica, spo2, presion_sistolica, presion_diastolica, temperatura
            ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            id_medico, id_dispositivo, id_paciente, fecha, hora,
            bateria, impedancia, frecuencia_cardiaca, hrv,
            actividad_fisica, spo2, presion_sistolica, presion_diastolica, temperatura
        ))
        con.commit()
        print(f"\n Telemetría registrada con ID {cur.lastrowid}.")
        

        # Análisis automático de alertas al guardar
        print("\n--- Resultado del Análisis Automático ---")
        analizar_telemetria(bateria, impedancia, frecuencia_cardiaca, hrv, actividad_fisica, spo2)

    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al registrar telemetría: {e}")

    finally:
        if con:
            con.close()

# ── Listar telemetrías de un paciente ─────────────────────────
def listar_telemetrias_paciente():
    print("\n--- Consultar Telemetrías por Paciente ---")
    con = None
    try:
        id_paciente = validar_no_vacio(input("ID del paciente (cédula): "), "ID paciente")
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("""
            SELECT id_registro, fecha_registro, hora_registro, id_dispositivo,
                   bateria, impedancia, frecuencia_cardiaca, hrv,
                   actividad_fisica, spo2
            FROM Telemetrias
            WHERE id_paciente = %s
            ORDER BY fecha_registro DESC, hora_registro DESC
        """, (id_paciente,))
        filas = cur.fetchall()
        if not filas:
            print("No se encontraron registros para ese paciente.")
            return
        encabezado = ("{:<5} {:<12} {:<8} {:<12} {:<8} {:<10} {:<10} {:<8} {:<8} {:<8}")
        print()
        print(encabezado.format("ID", "Fecha", "Hora", "Dispositivo",
                                    "Bat%", "Imped(Ω)", "FC(bpm)", "HRV", "ActH", "SpO2"))
        print("-" * 95)
        for f in filas:
            print(encabezado.format(*f))
    except Exception as e:
        print(f"Error al consultar: {e}")

    finally:
        if con:
            con.close()

# ── Filtrar por rango de fechas ───────────────────────────────
def filtrar_por_fechas():
    print("\n--- Filtrar Telemetrías por Rango de Fechas ---")
    con = None
    try:
        fecha_ini = validar_fecha(input("Fecha inicial (YYYY-MM-DD): "))
        fecha_fin = validar_fecha(input("Fecha final  (YYYY-MM-DD): "))

        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("""
            SELECT id_registro, id_paciente, fecha_registro, id_dispositivo,
                   bateria, frecuencia_cardiaca, hrv, spo2
            FROM Telemetrias
            WHERE fecha_registro BETWEEN %s AND %s
            ORDER BY fecha_registro
        """, (fecha_ini, fecha_fin))
        filas = cur.fetchall()
        if not filas:
            print("No hay registros en ese rango de fechas.")
            return
        for f in filas:
            print(f"ID:{f[0]} | Paciente:{f[1]} | Fecha:{f[2]} | Disp:{f[3]} | "
                      f"Bat:{f[4]}% | FC:{f[5]}bpm | HRV:{f[6]}ms | SpO2:{f[7]}%")
    except Exception as e:
        print(f"Error al filtrar: {e}")

    finally: 
        if con:
            con.close()

# ── Filtrar por ID de dispositivo ─────────────────────────────
def filtrar_por_dispositivo():
    print("\n--- Filtrar Telemetrías por Dispositivo ---")
    con = None
    try:
        id_disp = validar_no_vacio(input("ID del dispositivo: "), "ID dispositivo")
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("""
            SELECT id_registro, id_paciente, fecha_registro,
                   bateria, frecuencia_cardiaca, hrv, spo2
            FROM Telemetrias
            WHERE id_dispositivo = %s
            ORDER BY fecha_registro DESC
        """, (id_disp,))
        filas = cur.fetchall()
        if not filas:
            print("No se encontraron registros para ese dispositivo.")
            return
        for f in filas:
            print(f"ID:{f[0]} | Paciente:{f[1]} | Fecha:{f[2]} | "
                      f"Bat:{f[3]}% | FC:{f[4]}bpm | HRV:{f[5]}ms | SpO2:{f[6]}%")
    except Exception as e:
        print(f"Error al filtrar: {e}")

    finally:
        if con:
            con.close()

# ── Análisis de tendencia semanal ─────────────────────────────
def analizar_semana():
    from alertas import analizar_tendencia_semanal
    print("\n--- Análisis de Tendencia Semanal ---")
    con = None
    try:
        id_paciente = validar_no_vacio(input("ID del paciente: "), "ID paciente")
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("""
            SELECT bateria, hrv, frecuencia_cardiaca, spo2
            FROM Telemetrias
            WHERE id_paciente = %s
            ORDER BY fecha_registro DESC, hora_registro DESC
            LIMIT 7
        """, (id_paciente,))
        filas = cur.fetchall()

        if len(filas) < 2:
            print("Se necesitan al menos 2 registros de la semana para el análisis.")
            return

        registros = [{"bateria": f[0], "hrv": f[1]} for f in filas]
        analizar_tendencia_semanal(registros)
    except Exception as e:
        print(f"Error en análisis semanal: {e}")

    finally:
        if con:
            con.close()

# ── Menú de telemetrías ───────────────────────────────────────
def menu_telemetria(id_medico):
    while True:
        print("\n=== Gestión de Telemetrías ===")
        print("1. Registrar telemetría")
        print("2. Consultar telemetrías de un paciente")
        print("3. Filtrar por rango de fechas")
        print("4. Filtrar por dispositivo")
        print("5. Análisis de tendencia semanal")
        print("6. Volver")
        opcion = input("Opción: ").strip()

        if opcion == "1":
            registrar_telemetria(id_medico)
        elif opcion == "2":
            listar_telemetrias_paciente()
        elif opcion == "3":
            filtrar_por_fechas()
        elif opcion == "4":
            filtrar_por_dispositivo()
        elif opcion == "5":
            analizar_semana()
        elif opcion == "6":
            break
        else:
            print("Opción no válida.")
