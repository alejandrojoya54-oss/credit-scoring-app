import pandas as pd
from src.score import calcular_score
from src.rules import reglas_credito

def decision_credito(row, monto, plazo, model):

    # ----------------------------
    # Preparar datos para el modelo
    # ----------------------------
    X = pd.DataFrame([[
        row['ingresos'],
        row['gastos'],
        row['deudas'],
        row['pagos_deudas'],
        row['ahorros'],
        row['endeudamiento'],
        row['capacidad_pago'],
        row['ratio_ahorro'],
        row['estabilidad'],
        row['mora_flag']
    ]], columns=[
        'ingresos','gastos','deudas','pagos_deudas','ahorros',
        'endeudamiento','capacidad_pago','ratio_ahorro','estabilidad','mora_flag'
    ])

    # ----------------------------
    # Probabilidad del modelo
    # ----------------------------
    prob = model.predict_proba(X)[0][1]

    # ----------------------------
    # Score
    # ----------------------------
    score = calcular_score(row)

    # ----------------------------
    # Reglas
    # ----------------------------
    reglas = reglas_credito(row, monto, plazo)

    # ----------------------------
    # Penalización
    # ----------------------------
    penalizacion = len(reglas)

    # ----------------------------
    # Lógica de decisión
    # ----------------------------

    # 🚨 Casos críticos
    if penalizacion >= 3:
        estado = "Rechazado"

    # ⚠️ Casos con alertas
    elif penalizacion >= 1:
        if prob >= 0.7 and score >= 500:
            estado = "Aprobado"
        else:
            estado = "En estudio"

    # ✅ Casos limpios
    elif prob >= 0.4:
        estado = "Aprobado"

    elif prob >= 0.3:
        estado = "En estudio"

    else:
        estado = "Rechazado"

    return estado, prob, score, reglas
