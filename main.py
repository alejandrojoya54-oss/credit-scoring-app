import pandas as pd

from src.features import crear_features
from src.model import entrenar_modelo
from src.simulator import SimuladorCredito

# Cargar data
df = pd.read_csv("data/afiliados.csv")

# Crear features
df = crear_features(df)

# Entrenar modelo
model = entrenar_modelo(df)

# Crear simulador
sim = SimuladorCredito(df, model)

# Simulación
resultado = sim.simular(
    cedula=103309105,
    monto=1000000,
    plazo=60,
    linea_credito="Libre inversion"
)

for k, v in resultado.items():
    print(f"{k}: {v}")