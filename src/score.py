def calcular_score(row):

    # ✅ componentes normalizados (0 a 1)
    endeudamiento = min(row['endeudamiento'], 1)
    capacidad = row['capacidad_pago'] / (row['ingresos'] + 1)
    ahorro = row['ratio_ahorro']
    estabilidad = min(row['estabilidad'] / 20, 1)

    # ✅ pesos (tipo banco real)
    score = 0

    score += 300 * (1 - endeudamiento)
    score += 200 * capacidad
    score += 150 * ahorro
    score += 150 * estabilidad

    if row['mora_flag'] == 1:
        score -= 200

    # ✅ llevar a escala 300–850
    score = 300 + (score / 800) * 550

    return int(max(300, min(850, score)))