import pandas as pd
import os

from src.features import crear_features
from src.decision import decision_credito
from src.rules import reglas_credito, calcular_cuota


class SimuladorCredito:

    def __init__(self, df, model):
        self.df = df
        self.model = model

    def simular(self, cedula, monto, plazo, linea_credito):

        # ----------------------------
        # Buscar cliente
        # ----------------------------
        row = self.df[self.df['cedula'] == cedula]

        if row.empty:
            return "Cliente no encontrado"

        # ----------------------------
        # Crear features
        # ----------------------------
        row = crear_features(row).iloc[0]

        # ----------------------------
        # Calcular cuota real
        # ----------------------------
        cuota = calcular_cuota(monto, plazo)

        # ----------------------------
        # Obtener decisión
        # ----------------------------
        estado, prob, score, razones = decision_credito(
            row, monto, plazo, self.model
        )

        # ----------------------------
        # Construir resultado
        # ----------------------------
        resultado = {
            "cedula": cedula,
            "monto": monto,
            "plazo": plazo,
            "cuota": round(cuota, 2),
            "linea_credito": linea_credito,
            "estado": estado,
            "probabilidad": float(prob),
            "score": score,
            "observaciones": "; ".join(razones)
        }

        # ----------------------------
        # Guardar solicitud
        # ----------------------------
        self.guardar_solicitud(resultado)

        return resultado

    def guardar_solicitud(self, resultado):

        ruta = "data/solicitudes.csv"
        df_new = pd.DataFrame([resultado])

        if os.path.exists(ruta):
            df_new.to_csv(ruta, mode='a', header=False, index=False)
        else:
            df_new.to_csv(ruta, index=False)