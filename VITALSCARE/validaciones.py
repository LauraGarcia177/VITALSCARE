
# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: validaciones.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Funciones de validación de datos numéricos y alfabéticos
# =============================================================

def validar_alfabetico(texto, nombre_campo):
    """Valida que un campo solo contenga letras y espacios."""
    if not texto.strip():
        raise ValueError(f"El campo '{nombre_campo}' no puede estar vacío.")
    if not all(c.isalpha() or c.isspace() for c in texto):
        raise ValueError(f"El campo '{nombre_campo}' solo debe contener letras.")
    return texto.strip()

def validar_entero(valor_str, nombre_campo, minimo=None, maximo=None):
    """Valida que un valor sea un entero y esté dentro del rango indicado."""
    try:
        valor = int(valor_str)
    except ValueError:
        raise ValueError(f"El campo '{nombre_campo}' debe ser un número entero.")
    if minimo is not None and valor < minimo:
        raise ValueError(f"'{nombre_campo}' debe ser mayor o igual a {minimo}.")
    if maximo is not None and valor > maximo:
        raise ValueError(f"'{nombre_campo}' debe ser menor o igual a {maximo}.")
    return valor

def validar_decimal(valor_str, nombre_campo, minimo=None, maximo=None):
    """Valida que un valor sea un número decimal y esté dentro del rango indicado."""
    try:
        valor = float(valor_str)
    except ValueError:
        raise ValueError(f"El campo '{nombre_campo}' debe ser un número decimal.")
    if minimo is not None and valor < minimo:
        raise ValueError(f"'{nombre_campo}' debe ser mayor o igual a {minimo}.")
    if maximo is not None and valor > maximo:
        raise ValueError(f"'{nombre_campo}' debe ser menor o igual a {maximo}.")
    return valor

def validar_correo(correo):
    """Valida que el correo tenga un formato básico."""
    if "@" not in correo or "." not in correo.split("@")[-1]:
        raise ValueError("El correo electrónico no tiene un formato válido.")
    return correo.strip()

def validar_fecha(fecha_str):
    """Valida que la fecha tenga formato YYYY-MM-DD."""
    from datetime import datetime
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
    except ValueError:
        raise ValueError("La fecha debe tener el formato YYYY-MM-DD.")
    return fecha_str

def validar_no_vacio(texto, nombre_campo):
    """Valida que un campo de texto no esté vacío."""
    if not texto.strip():
        raise ValueError(f"El campo '{nombre_campo}' no puede estar vacío.")
    return texto.strip()

from datetime import datetime

def validar_hora(mensaje):
    while True:
        hora = input(mensaje)

        try:
            datetime.strptime(hora, "%H:%M")
            return hora

        except ValueError:
            print("Error: formato válido HH:MM")