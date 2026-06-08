Sistema de Telemonitoreo Médico Inteligente-VITALSCARE

Descripción

STEM-DMI (Sistema de Telemonitoreo Médico Inteligente) es una aplicación desarrollada en Python para la gestión y monitoreo de pacientes portadores de dispositivos cardíacos implantables, como marcapasos y desfibriladores automáticos implantables (DAI).

El sistema permite administrar médicos, dispositivos y registros de telemetría clínica, además de almacenar eventos clínicos en MongoDB y generar reportes para seguimiento médico.

⸻

Objetivos del Proyecto

* Gestionar información de médicos especialistas.
* Gestionar dispositivos cardíacos implantables.
* Registrar telemetrías clínicas de pacientes.
* Detectar alertas automáticas a partir de parámetros biomédicos.
* Registrar eventos clínicos en una bitácora NoSQL.
* Generar reportes clínicos en formatos TXT y JSON.
* Implementar autenticación y control de acceso por roles.

⸻

Tecnologías Utilizadas

Lenguaje de Programación

* Python 3.x

Bases de Datos

* MySQL
* MongoDB

Librerías Principales

* mysql-connector-python
* pymongo
* json
* datetime
* os

⸻

Estructura del Proyecto

STEM_DMI/
│
├── main.py
├── autenticacion.py
├── conexion_mysql.py
├── gestion_admin.py
├── gestion_medicos.py
├── gestion_dispositivos.py
├── gestion_telemetria.py
├── bitacora_mongo.py
├── reportes.py
├── validaciones.py
│
├── usuarios.json
│
├── reportes/
│   ├── reporte_*.txt
│   └── reporte_*.json
│
└── README.md

⸻

Funcionalidades

Módulo de Autenticación

* Inicio de sesión mediante usuario y contraseña.
* Control de acceso basado en roles.
* Validación de credenciales desde archivo JSON.

Gestión de Administradores

* Registrar administradores.
* Consultar administradores.
* Modificar administradores.
* Eliminar administradores.

Gestión de Médicos

* Registrar médicos especialistas.
* Consultar médicos.
* Modificar médicos.
* Eliminar médicos.

Gestión de Dispositivos

* Registrar dispositivos implantables.
* Consultar dispositivos.
* Modificar dispositivos.
* Eliminar dispositivos.

Gestión de Telemetría

Registro de:

* Batería restante.
* Impedancia de electrodos.
* Frecuencia cardíaca.
* Variabilidad cardíaca (HRV).
* Actividad física.
* Saturación de oxígeno (SpO₂).
* Presión arterial.
* Temperatura corporal.

Además, el sistema realiza un análisis automático para detectar posibles alertas clínicas.

Bitácora Clínica

Registro y consulta de eventos clínicos mediante MongoDB.

Ejemplos:

* Taquicardia ventricular.
* Arritmias.
* Alertas médicas.
* Eventos de seguimiento clínico.

Reportes

Generación de:

* Reportes TXT.
* Reportes JSON.

⸻

Requisitos de Instalación

Python

Instalar Python 3.10 o superior.

Dependencias

Instalar las librerías necesarias:

pip install mysql-connector-python
pip install pymongo

MySQL

Crear la base de datos:

CREATE DATABASE info1_pf20261;

Importar posteriormente las tablas proporcionadas en el proyecto.

MongoDB

Verificar que el servicio de MongoDB se encuentre activo antes de ejecutar el sistema.

⸻

Ejecución del Proyecto

Desde la carpeta raíz del proyecto ejecutar:

python main.py

⸻

Roles del Sistema

Administrador

Permite:

* Gestionar administradores.
* Gestionar médicos.
* Gestionar dispositivos.
* Consultar telemetrías.
* Generar reportes.

Médico

Permite:

* Registrar telemetrías.
* Registrar eventos clínicos.
* Consultar eventos clínicos.
* Generar reportes.

⸻

Validaciones Implementadas

* Formato de fecha (YYYY-MM-DD).
* Formato de hora (HH:MM).
* Rangos numéricos para parámetros biomédicos.
* Campos obligatorios.
* Verificación de datos antes de registrar información.

⸻

Autores

Proyecto académico desarrollado para la asignatura de Informática 1. 

Universidad de Antioquia

Integrantes:

  Laura Valentina Garcia Santos
  Sahily Valeria Corvacho Chavez

Año: 2026
