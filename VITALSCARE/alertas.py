# =============================================================
#Integrantes:
#Laura Valentina Garcia Santos
#Sahily Valeria Corvacho Chavez
# Módulo: alertas.py
# Proyecto: STEM-DMI - Sistema de Telemonitoreo Inteligente-VITALSCARE
# Descripción: Análisis automático de telemetrías y generación de alertas
#
# Umbrales clínicos de referencia:
#   - Frecuencia cardíaca:  < 40 bpm  → Bradicardia severa
#                           > 120 bpm → Taquicardia
#   - HRV:                  < 20 ms   → Condición desfavorable (alto riesgo)
#                           > 150 ms  → Anomalía por exceso
#   - Batería:              < 20%     → Requiere cambio inmediato
#                           < 35%     → Advertencia de batería baja
#   - Impedancia electrodos:< 200 Ω  → Posible cortocircuito en electrodo
#                           > 1500 Ω → Posible fractura de electrodo
#   - SpO2:                 < 90%     → Hipoxemia, requiere atención
#   - Actividad física:     > 12 h/día→ Dato inusual, verificar sensor
# =============================================================

def analizar_telemetria(bateria, impedancia, frec_cardiaca, hrv, horas_actividad, spo2):
    """
    Evalúa los valores de una telemetría contra umbrales clínicos.
    Imprime alertas en consola y retorna una lista de mensajes de alerta.
    """
    alertas = []

    # --- Batería del dispositivo ---
    if bateria < 20:
        alertas.append("⚠ ALERTA CRÍTICA: Batería por debajo del 20%. Se requiere cambio de batería INMEDIATO.")
    elif bateria < 35:
        alertas.append("⚠ ADVERTENCIA: Batería baja (< 35%). Programar cambio pronto.")

    # --- Impedancia de electrodos ---
    if impedancia < 200:
        alertas.append("⚠ ALERTA: Impedancia muy baja (< 200 Ω). Posible cortocircuito en electrodo. Revisión urgente.")
    elif impedancia > 1500:
        alertas.append("⚠ ALERTA: Impedancia muy alta (> 1500 Ω). Posible fractura de electrodo. Revisión urgente.")

    # --- Frecuencia cardíaca ---
    if frec_cardiaca < 40:
        alertas.append("⚠ ALERTA CRÍTICA: Bradicardia severa detectada (< 40 bpm). Atención médica inmediata.")
    elif frec_cardiaca > 120:
        alertas.append("⚠ ALERTA: Taquicardia detectada (> 120 bpm). Condición desfavorable, se requiere atención.")

    # --- HRV (Variabilidad de frecuencia cardíaca) ---
    if hrv < 20:
        alertas.append("⚠ ALERTA: HRV muy baja (< 20 ms). Condición desfavorable, se requiere atención inmediata.")
    elif hrv > 150:
        alertas.append("⚠ ADVERTENCIA: HRV inusualmente alta (> 150 ms). Verificar medición.")

    # --- SpO2 (Saturación de oxígeno) ---
    if spo2 < 90:
        alertas.append("⚠ ALERTA CRÍTICA: SpO2 menor al 90%. Hipoxemia detectada. Atención inmediata.")
    elif spo2 < 94:
        alertas.append("⚠ ADVERTENCIA: SpO2 por debajo del 94%. Monitorear de cerca.")

    # --- Horas de actividad física ---
    if horas_actividad > 12:
        alertas.append("⚠ ADVERTENCIA: Horas de actividad inusualmente altas (> 12 h). Verificar sensor.")

    # --- Sin alertas ---
    if not alertas:
        print("✔ Todos los parámetros se encuentran dentro de rangos normales.")
    else:
        print("\n" + "!"*55)
        for alerta in alertas:
            print(alerta)
        print("!"*55)

    return alertas


def analizar_tendencia_semanal(registros_semana):
    """
    Recibe una lista de diccionarios con registros de la semana
    y evalúa tendencias preocupantes en batería y HRV.
    """
    if len(registros_semana) < 2:
        print("Se necesitan al menos 2 registros para analizar tendencias.")
        return

    baterias = [r["bateria"] for r in registros_semana]
    hrvs     = [r["hrv"]     for r in registros_semana]

    promedio_hrv     = sum(hrvs) / len(hrvs)
    tendencia_bateria = baterias[0] - baterias[-1]  # Negativo = bajando

    print("\n--- Análisis de Tendencia Semanal ---")
    print(f"  Promedio HRV de la semana: {promedio_hrv:.1f} ms")
    print(f"  Variación de batería:      {tendencia_bateria:+.1f}%")

    if promedio_hrv < 20:
        print("⚠ ALERTA: El promedio de HRV semanal es muy bajo. Condición desfavorable, se requiere atención inmediata.")
    if tendencia_bateria < -15:
        print("⚠ ALERTA: La batería ha caído más de 15% en la semana. Se requiere cambio de batería inmediato.")