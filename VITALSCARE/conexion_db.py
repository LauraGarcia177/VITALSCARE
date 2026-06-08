
# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: conexion_db.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Funciones de conexión a MySQL y MongoDB
# =============================================================

import mysql.connector
from pymongo import MongoClient

# --- Configuración de bases de datos ---
DB_NAME     = "Info1_PF20261"
DB_USER     = "informatica1"
DB_PASSWORD = "info20261"
DB_HOST     = "localhost"

MONGO_URI   = "mongodb://localhost:27017/"

def conectar_mysql():
    """Retorna una conexión activa a MySQL."""
    try:
        conexion = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        return conexion
    except mysql.connector.Error as e:
        raise ConnectionError(f"Error al conectar con MySQL: {e}")

def conectar_mongodb():
    """Retorna la base de datos MongoDB del proyecto."""
    try:
        cliente = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
        cliente.server_info()  # Verifica que la conexión sea exitosa
        return cliente[DB_NAME]
    except Exception as e:
        raise ConnectionError(f"Error al conectar con MongoDB: {e}")