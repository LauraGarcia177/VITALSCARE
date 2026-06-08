# =============================================================
# Integrantes:
# Laura Valentina Garcia Santos
# Sahily Valeria Corvacho Chavez
# Módulo: main.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Punto de entrada del sistema. Maneja la autenticación del usuario y dirige el flujo principal según el rol (administrador o médico), integrando los módulos de gestión de usuarios, dispositivos, telemetría, bitácora en MongoDB y generación de reportes.
# =============================================================
from autenticacion import iniciar_sesion

from gestion_admin import menu_administradores
from gestion_medicos import menu_medicos
from gestion_dispositivos import menu_dispositivos
from gestion_telemetria import registrar_telemetria
from bitacora_mongo import (
    registrar_evento,
    consultar_eventos_paciente
)

from reportes import (
    generar_reporte_txt,
    generar_reporte_json
)

def menu_admin():

    while True:

        print("\n===== ADMINISTRADOR =====")
        print("1. Administradores")
        print("2. Médicos")
        print("3. Dispositivos")
        print("4. Telemetrías")
        print("5. Reporte TXT")
        print("6. Reporte JSON")
        print("7. Salir")

        op = input("Opción: ")

        if op == "1":
            menu_administradores()

        elif op == "2":
            menu_medicos()

        elif op == "3":
            menu_dispositivos()

        elif op == "4":
            registrar_telemetria(usuario["id"])

        elif op == "5":
            generar_reporte_txt()

        elif op == "6":
            generar_reporte_json()

        elif op == "7":
            break

def menu_medico(nombre_medico):
        
    while True:
        print("\n===== MENÚ MÉDICO =====")
        print("1. Registrar telemetría")
        print("2. Registrar evento clínico")
        print("3. Consultar eventos clínicos")
        print("4. Reporte TXT")
        print("5. Reporte JSON")
        print("6. Salir")

        op = input("Seleccione: ")

        if op == "1":
            id_medico = int(input("Ingrese su ID de médico"))
            registrar_telemetria(id_medico)

        elif op == "2":
            registrar_evento(nombre_medico)

        elif op == "3":
            consultar_eventos_paciente()

        elif op == "4":
            generar_reporte_txt()

        elif op == "5":
            generar_reporte_json()

        elif op == "6":
            break

        else:
            print("Opción inválida")

usuario = iniciar_sesion()

if usuario and usuario[0] is not None:

    rol = usuario[1].lower()

    if rol == "administrador":
        menu_admin()

    elif rol == "medico":
        menu_medico(usuario[0])
    else:
        print(f"Rol no reconocido: {rol}")
