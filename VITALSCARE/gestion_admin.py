# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: gestion_admin.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: CRUD de administradores (Ingenieros Biomédicos) en MySQL
# =============================================================

from conexion_db import conectar_mysql
from validaciones import validar_no_vacio, validar_alfabetico

# ── Listar todos los administradores ──────────────────────────
def listar_administradores():
    try:
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("SELECT id_admin, nombre, area FROM Administradores")
        filas = cur.fetchall()
        if not filas:
            print("No hay administradores registrados.")
        else:
            print("\n{:<6} {:<25} {:<30}".format("ID", "Nombre", "Área Encargada"))
            print("-" * 62)
            for fila in filas:
                print("{:<6} {:<25} {:<30}".format(*fila))
    except Exception as e:
        print(f"Error al listar administradores: {e}")
    finally:
        con.close()

# ── Registrar nuevo administrador ────────────────────────────
def registrar_administrador():
    print("\n--- Registrar Ingeniero Biomédico ---")
    try:
        nombre = validar_alfabetico(input("Nombre completo: "), "Nombre")
        area   = validar_no_vacio(input("Área encargada: "), "Área")

        con = conectar_mysql()
        cur = con.cursor()
        cur.execute(
            "INSERT INTO Administradores (nombre, area) VALUES (%s, %s)",
            (nombre, area)
        )
        con.commit()
        print(f"✔ Administrador '{nombre}' registrado con ID {cur.lastrowid}.")
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al registrar: {e}")
    finally:
        con.close()

# ── Modificar administrador ───────────────────────────────────
def modificar_administrador():
    print("\n--- Modificar Ingeniero Biomédico ---")
    try:
        id_admin = int(input("ID del administrador a modificar: "))
        nombre   = validar_alfabetico(input("Nuevo nombre: "), "Nombre")
        area     = validar_no_vacio(input("Nueva área: "), "Área")

        con = conectar_mysql()
        cur = con.cursor()
        cur.execute(
            "UPDATE Administradores SET nombre=%s, area=%s WHERE id_admin=%s",
            (nombre, area, id_admin)
        )
        con.commit()
        if cur.rowcount == 0:
            print("No se encontró el administrador con ese ID.")
        else:
            print("✔ Administrador actualizado correctamente.")
    except ValueError as e:
        print(f"Dato inválido: {e}")
    except Exception as e:
        print(f"Error al modificar: {e}")
    finally:
        con.close()

# ── Eliminar administrador ────────────────────────────────────
def eliminar_administrador():
    print("\n--- Dar de baja Ingeniero Biomédico ---")
    try:
        id_admin = int(input("ID del administrador a eliminar: "))
        con = conectar_mysql()
        cur = con.cursor()
        cur.execute("DELETE FROM Administradores WHERE id_admin=%s", (id_admin,))
        con.commit()
        if cur.rowcount == 0:
            print("No se encontró el administrador con ese ID.")
        else:
            print("✔ Administrador eliminado.")
    except ValueError:
        print("El ID debe ser un número entero.")
    except Exception as e:
        print(f"Error al eliminar: {e}")
    finally:
        con.close()

# ── Menú de gestión de administradores ───────────────────────
def menu_administradores():
    while True:
        print("\n=== Gestión de Administradores ===")
        print("1. Listar administradores")
        print("2. Registrar administrador")
        print("3. Modificar administrador")
        print("4. Eliminar administrador")
        print("5. Volver")
        opcion = input("Opción: ").strip()

        if opcion == "1":
            listar_administradores()
        elif opcion == "2":
            registrar_administrador()
        elif opcion == "3":
            modificar_administrador()
        elif opcion == "4":
            eliminar_administrador()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")