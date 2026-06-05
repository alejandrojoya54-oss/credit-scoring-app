def crear_features(df):
    df['endeudamiento'] = df['deudas'] / df['ingresos']
    df['capacidad_pago'] = df['ingresos'] - df['gastos'] - df['pagos_deudas']
    df['ratio_ahorro'] = df['ahorros'] / (df['ingresos'] + 1)
    df['estabilidad'] = df['antiguedad_empresa'] + df['antiguedad_fondo']
    df['mora_flag'] = df['historial_mora'].map({'Sí':1,'No':0})
    return df