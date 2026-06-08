# =============================================================
# Integrantes:
# Laura Valentina Garcia Santos
# Sahily Valeria Corvacho Chavez
# Módulo: gestion_dispositivos.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: CRUD de dispositivos biomédicos conectados al sistema en MySQL
# =============================================================


from conexion_db import conectar_mysql
from validaciones import (validar_no_vacio, validar_fecha)

def registrar_dispositivo():

    try:

        id_paciente = validar_no_vacio(input("ID paciente: "), "ID paciente")
        tipo = validar_no_vacio(input("Tipo (Marcapasos/DAI): "), "Tipo")
        marca = validar_no_vacio(input("Marca: "), "Marca")
        modelo = validar_no_vacio(input("Modelo: "), "Modelo")
        fecha = validar_fecha(input("Fecha implante (YYYY-MM-DD): "))

        con = conectar_mysql()
        cur = con.cursor()

        cur.execute("""
        INSERT INTO Dispositivos
        (id_paciente,tipo,marca,modelo,fecha_implante)
        VALUES(%s,%s,%s,%s,%s)
        """,(id_paciente,tipo,marca,modelo,fecha))

        con.commit()
        con.close()

        print("Dispositivo registrado")

    except Exception as e:
        print(e)

def listar_dispositivos():

    con = conectar_mysql()
    cur = con.cursor()

    cur.execute("SELECT * FROM Dispositivos")

    filas = cur.fetchall()

    for fila in filas:
        print(fila)

    con.close()

def modificar_dispositivo():

    id_disp = input("ID dispositivo: ")

    marca = input("Nueva marca: ")
    modelo = input("Nuevo modelo: ")

    con = conectar_mysql()
    cur = con.cursor()

    cur.execute("""
    UPDATE Dispositivos
    SET marca=%s,
        modelo=%s
    WHERE id_dispositivo=%s
    """,(marca,modelo,id_disp))

    con.commit()
    con.close()

    print("Dispositivo actualizado")

def eliminar_dispositivo():

    id_disp = input("ID dispositivo: ")

    con = conectar_mysql()
    cur = con.cursor()

    cur.execute("""
    DELETE FROM Dispositivos
    WHERE id_dispositivo=%s
    """,(id_disp,))

    con.commit()
    con.close()

    print("Dispositivo eliminado")

def menu_dispositivos():

    while True:

        print("\n1. Registrar")
        print("2. Listar")
        print("3. Modificar")
        print("4. Eliminar")
        print("5. Volver")

        op = input("Opción: ")

        if op=="1":
            registrar_dispositivo()

        elif op=="2":
            listar_dispositivos()

        elif op=="3":
            modificar_dispositivo()

        elif op=="4":
            eliminar_dispositivo()

        elif op=="5":
            break