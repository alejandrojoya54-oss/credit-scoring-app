def calcular_cuota(monto, plazo, tasa=0.02):
    if tasa == 0:
        return monto / plazo

    cuota = monto * (tasa * (1 + tasa)**plazo) / ((1 + tasa)**plazo - 1)
    return cuota


def reglas_credito(row, monto, plazo):

    cuota = calcular_cuota(monto, plazo)
    razones = []

    # ✅ Endeudamiento más flexible
    if row['endeudamiento'] > 0.65:
        razones.append("Alto endeudamiento")

    # ✅ CAPACIDAD REAL (esto es lo importante)
    if row['capacidad_pago'] < cuota:
        razones.append("Capacidad insuficiente para la cuota")

    # ✅ Mora sigue siendo crítica
    if row['mora_flag'] == 1:
        razones.append("Historial de mora")

    # ✅ Antigüedad
    if row['antiguedad_fondo'] < 0.5:
        razones.append("Baja antigüedad")

    # ✅ Ahorro mínimo
    if row['ahorros'] < 0.05 * monto:
        razones.append("Bajo ahorro")

    return razones