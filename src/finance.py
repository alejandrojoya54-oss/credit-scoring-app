def calcular_cuota(monto, plazo, tasa=0.02):
    """
    Calcula la cuota mensual usando sistema francés
    tasa = 2% mensual (puedes ajustar)
    """

    if tasa == 0:
        return monto / plazo

    cuota = monto * (tasa * (1 + tasa)**plazo) / ((1 + tasa)**plazo - 1)
    return cuota