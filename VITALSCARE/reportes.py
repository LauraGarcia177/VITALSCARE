# =============================================================
# Integrantes:
# Laura Valentina Garcia Santos
# Sahily Valeria Corvacho Chavez
# Módulo: reportes.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Generación de reportes clínicos en formatos TXT y JSON a partir de los datos de telemetría almacenados en MySQL.
# =============================================================
from conexion_db import conectar_mysql
import json

def generar_reporte_txt():

    paciente = input("ID paciente: ")

    con = conectar_mysql()
    cur = con.cursor()

    cur.execute("""
    SELECT *
    FROM Telemetrias
    WHERE id_paciente=%s
    """,(paciente,))

    registros = cur.fetchall()

    with open(
        f"reporte_{paciente}.txt",
        "w",
        encoding="utf-8"
    ) as archivo:

        archivo.write(f"REPORTE PACIENTE {paciente}\n")
        archivo.write("="*60 + "\n\n")

        for fila in registros:
            archivo.write(str(fila))
            archivo.write("\n")

    con.close()

    print("Reporte TXT generado correctamente")

def generar_reporte_json():

    paciente = input("ID paciente: ")

    con = conectar_mysql()
    cur = con.cursor()

    cur.execute("""
    SELECT *
    FROM Telemetrias
    WHERE id_paciente=%s
    """,(paciente,))

    registros = cur.fetchall()

    columnas = [desc[0] for desc in cur.description]

    datos = []

    for fila in registros:
        datos.append(dict(zip(columnas, fila)))

    with open(
        f"reporte_{paciente}.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            datos,
            f,
            indent=4,
            default=str
        )

    con.close()

    print("Reporte JSON generado correctamente")