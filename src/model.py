from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

def entrenar_modelo(df):

    df = df.dropna(subset=['estado_credito'])

    df['target'] = df['estado_credito'].map({
        'Aprobado':1,
        'Rechazado':0
    })

    df = df[df['target'].notnull()]

    features = [
        'ingresos','gastos','deudas','pagos_deudas','ahorros',
        'endeudamiento','capacidad_pago','ratio_ahorro',
        'estabilidad','mora_flag'
    ]

    X = df[features]
    y = df['target']

    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2)

    model = RandomForestClassifier(n_estimators=200, max_depth=8)
    model.fit(X_train, y_train)

    return model