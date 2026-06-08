# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: gestion_medicos.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: CRUD de médicos especialistas (Medicos) en MySQL
# =============================================================

from conexion_db import conectar_mysql
from validaciones import validar_alfabetico, validar_correo, validar_no_vacio

# ── Listar médicos ────────────────────────────────────────────
def listar_medicos():
    try:
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("SELECT id_medico, nombre, especialidad, correo FROM Medicos")
        filas = cur.fetchall()
        if not filas:
            print("No hay médicos registrados.")
        else:
            print("\n{:<6} {:<25} {:<20} {:<30}".format("ID", "Nombre", "Especialidad", "Correo"))
            print("-" * 82)
            for fila in filas:
                print("{:<6} {:<25} {:<20} {:<30}".format(*fila))
    except Exception as e:
        print(f"Error al listar médicos: {e}")
    finally:
        con.close()

# ── Registrar médico ──────────────────────────────────────────
def registrar_medico():
    print("\n--- Registrar Médico Especialista ---")
    try:
        nombre       = validar_alfabetico(input("Nombre completo: "), "Nombre")
        especialidad = validar_no_vacio(input("Especialidad: "), "Especialidad")
        correo       = validar_correo(input("Correo electrónico: "))

        con = conectar_mysql()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO Medicos (nombre, especialidad, correo) VALUES (%s, %s, %s)",
            (nombre, especialidad, correo)
        )
        con.commit()
        print(f"✔ Médico '{nombre}' registrado con ID {cur.lastrowid}.")
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al registrar: {e}")
    finally:
        con.close()

# ── Modificar médico ──────────────────────────────────────────
def modificar_medico():
    print("\n--- Modificar Médico Especialista ---")
    try:
        id_med       = int(input("ID del médico a modificar: "))
        nombre       = validar_alfabetico(input("Nuevo nombre: "), "Nombre")
        especialidad = validar_no_vacio(input("Nueva especialidad: "), "Especialidad")
        correo       = validar_correo(input("Nuevo correo: "))

        con = conectar_mysql()
        cur = con.cursor()
        cur.execute(
            "UPDATE Medicos SET nombre=%s, especialidad=%s, correo=%s WHERE id_medico=%s",
            (nombre, especialidad, correo, id_med)
        )
        con.commit()
        if cur.rowcount == 0:
            print("No se encontró el médico con ese ID.")
        else:
            print("✔ Médico actualizado correctamente.")
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al modificar: {e}")
    finally:
        con.close()

# ── Eliminar médico ───────────────────────────────────────────
def eliminar_medico():
    print("\n--- Dar de baja Médico Especialista ---")
    try:
        id_med = int(input("ID del médico a eliminar: "))
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("DELETE FROM Medicos WHERE id_medico=%s", (id_med,))
        con.commit()
        if cur.rowcount == 0:
            print("No se encontró el médico con ese ID.")
        else:
            print("✔ Médico eliminado.")
    except ValueError:
        print("El ID debe ser un número entero.")
    except Exception as e:
        print(f"Error al eliminar: {e}")
    finally:
        con.close()

# ── Menú de gestión de médicos ────────────────────────────────
def menu_medicos():
    while True:
        print("\n=== Gestión de Médicos Especialistas ===")
        print("1. Listar médicos")
        print("2. Registrar médico")
        print("3. Modificar médico")
        print("4. Eliminar médico")
        print("5. Volver")
        opcion = input("Opción: ").strip()

        if opcion == "1":
            listar_medicos()
        elif opcion == "2":
            registrar_medico()
        elif opcion == "3":
            modificar_medico()
        elif opcion == "4":
            eliminar_medico()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")