
# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: autenticacion.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Login de usuarios verificando contra archivo JSON
# =============================================================

import json
import os

RUTA_JSON = os.path.join(os.path.dirname(__file__), "usuarios.json")

def iniciar_sesion():
    """
    Solicita usuario y contraseña, los valida contra usuarios.json.
    Retorna (nombre, rol) si es exitoso, o (None, None) si falla.
    """
    print("\n" + "="*50)
    print("   STEM-DMI | Sistema de Telemonitoreo Médico")
    print("="*50)
    print("         INICIO DE SESIÓN")
    print("="*50)

    try:
        with open(RUTA_JSON, "r", encoding="utf-8") as f:
            usuarios = json.load(f)
    except FileNotFoundError:
        print("ERROR: No se encontró el archivo de usuarios (usuarios.json).")
        return None, None
    except json.JSONDecodeError:
        print("ERROR: El archivo de usuarios está corrupto.")
        return None, None

    intentos = 3
    while intentos > 0:
        nombre   = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()

        for usuario in usuarios:
            if usuario["nombre"] == nombre and usuario["password"] == password:
                print(f"\n✔ Bienvenido/a, {nombre}. Rol: {usuario['rol'].upper()}")
                return nombre, usuario["rol"]

        intentos -= 1
        print(f"✘ Usuario o contraseña incorrectos. Intentos restantes: {intentos}")

    print("Acceso bloqueado por demasiados intentos fallidos.")
    return None, None