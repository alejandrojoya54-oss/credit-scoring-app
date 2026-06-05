import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.features import crear_features
from src.model import entrenar_modelo
from src.simulator import SimuladorCredito

sns.set_style("whitegrid")

# ----------------------------
# Cargar datos y modelo
# ----------------------------
@st.cache_data
def cargar_datos():
    df = pd.read_csv("data/afiliados.csv")
    df = crear_features(df)
    return df

@st.cache_resource
def cargar_modelo(df):
    return entrenar_modelo(df)

df = cargar_datos()
model = cargar_modelo(df)
sim = SimuladorCredito(df, model)

# ----------------------------
# Interfaz
# ----------------------------
st.title("🏦 Simulador de Crédito Inteligente")

cedula = st.number_input("Cédula", min_value=1, step=1)
monto = st.number_input("Monto solicitado", min_value=100000, step=100000)
plazo = st.slider("Plazo (meses)", 6, 120, 48)

linea_credito = st.selectbox(
    "Línea de crédito",
    ["Libre inversion", "Vivienda", "Educativo", "Consumo"]
)

# ----------------------------
# Simulación
# ----------------------------
if st.button("Simular crédito"):

    resultado = sim.simular(
        cedula=int(cedula),
        monto=monto,
        plazo=plazo,
        linea_credito=linea_credito
    )

    st.subheader("📊 Resultado del cliente")

    # Buscar fila original para ingresos
    row = df[df['cedula'] == int(cedula)]
    
    if row.empty:
        st.error("Cliente no encontrado")
    else:
        ingresos = row.iloc[0]['ingresos']

        # ----------------------------
        # SEMÁFORO
        # ----------------------------
        if resultado['estado'] == "Aprobado":
            st.success("🟢 APROBADO")
        elif resultado['estado'] == "En estudio":
            st.warning("🟡 EN ESTUDIO")
        else:
            st.error("🔴 RECHAZADO")

        # ----------------------------
        # DATOS
        # ----------------------------
        st.write(f"💰 **Cuota:** {round(resultado['cuota'],2)}")
        st.write(f"📊 **Score:** {resultado['score']}")
        st.write(f"📈 **Probabilidad:** {round(resultado['probabilidad'],2)}")
        st.write(f"📝 **Observaciones:** {resultado['observaciones']}")

        # ----------------------------
        # KPI
        # ----------------------------
        st.subheader("📊 Indicadores del cliente")

        col1, col2, col3 = st.columns(3)

        col1.metric("Score", resultado['score'])
        col2.metric("Probabilidad", round(resultado['probabilidad'],2))

        ratio = resultado['cuota'] / (ingresos + 1)
        col3.metric("Ratio cuota/ingreso", round(ratio,2))

        # ----------------------------
        # TASA DINÁMICA
        # ----------------------------
        st.subheader("💰 Tasa de interés estimada")

        score = resultado['score']

        if score > 700:
            tasa = 0.015
        elif score > 600:
            tasa = 0.02
        else:
            tasa = 0.025

        st.write(f"📉 Tasa mensual estimada: {tasa*100}%")

        # ----------------------------
        # GRÁFICA CUOTA VS INGRESOS
        # ----------------------------
        st.subheader("📉 Capacidad de pago")

        cuota = resultado['cuota']

        fig, ax = plt.subplots()
        ax.bar(["Ingresos", "Cuota"], [ingresos, cuota])

        ax.axhline(y=ingresos * 0.4, color='r', linestyle='--', label='40% ingresos')

        ax.set_ylabel("Valor")
        ax.legend()

        st.pyplot(fig)

# ----------------------------
# DASHBOARD DE CARTERA
# ----------------------------
st.subheader("📊 Análisis de cartera")

if st.button("Generar análisis de decisiones"):

    resultados = []

    for cedula_i in df['cedula'].head(50):
        res = sim.simular(
            cedula=int(cedula_i),
            monto=1000000,
            plazo=48,
            linea_credito="Libre inversion"
        )

        if isinstance(res, dict):
            resultados.append(res)

    df_res = pd.DataFrame(resultados)

    # ----------------------------
    # KPI GENERALES
    # ----------------------------
    st.subheader("📈 KPI de cartera")

    col1, col2, col3 = st.columns(3)

    col1.metric("Aprobados", (df_res['estado'] == "Aprobado").sum())
    col2.metric("En estudio", (df_res['estado'] == "En estudio").sum())
    col3.metric("Rechazados", (df_res['estado'] == "Rechazado").sum())

    # ----------------------------
    # GRÁFICO DECISIONES
    # ----------------------------
    st.subheader("Distribución de decisiones")

    fig1, ax1 = plt.subplots()
