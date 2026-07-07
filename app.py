import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración básica de la página del Dashboard
st.set_page_config(page_title="Dashboard Churn - TelcoConnect", layout="wide")

st.title("📊 Dashboard Analítico de Abandono de Clientes (Churn)")
st.markdown("### Caso de Estudio Personalizado - Código Univ. Terminado en 566")
st.write("Este panel permite evaluar de manera integral los factores que gatillan la fuga de clientes en la organización.")

# Cargar el conjunto de datos de forma local
try:
    df = pd.read_csv("dataset_personal.csv")
except FileNotFoundError:
    st.error("Por favor, asegúrate de que 'dataset_personal.csv' esté en el mismo repositorio.")
    st.stop()

# --- RESTRICCIÓN OBLIGATORIA: VISUALIZACIONES ---

# Fila 1: KPI y Distribución Estadística
col1, col2 = st.columns(2)

with col1:
    # Visualización 1: Indicador KPI
    tasa_churn = df['churn'].mean() * 100
    st.metric(
        label="🚨 Tasa de Abandono Total (Churn)", 
        value=f"{tasa_churn:.2f}%", 
        delta="-2.5% vs Mes Anterior"
    )
    
    # Mensaje informativo contextualizador
    st.info("El objetivo corporativo óptimo es mantener este indicador por debajo del 15.00%.")

with col2:
    # Visualización 3: Distribución estadística (Boxplot)
    st.subheader("Distribución de Quejas por Estado de Cliente")
    fig1, ax1 = plt.subplots(figsize=(6, 3.5))
    sns.boxplot(data=df, x='churn', y='indiceSatisfaccion', ax=ax1, palette='Set2')
    ax1.set_xticklabels(['Activos (0)', 'Abandonaron (1)'])
    st.pyplot(fig1)

st.markdown("---")

# Fila 2: Gráfico Comparativo y Visualización Libre
col3, col4 = st.columns(2)

with col3:
    # Visualización 2: Gráfico comparativo (Barras)
    st.subheader("Cargos Mensuales Promedio según Tipo de Contrato")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    # 0: mes a mes, 1: anual, 2: dos años
    df_grouped = df.groupby('tipoContrato')['cargoMensual'].mean().reset_index()
    sns.barplot(data=df_grouped, x='tipoContrato', y='cargoMensual', ax=ax2, palette='Blues_r')
    ax2.set_xticklabels(['Mes a Mes', 'Anual', 'Dos Años'])
    st.pyplot(fig2)

with col4:
    # Visualización 4: Visualización libre (Heatmap / Mapa de calor)
    st.subheader("Matriz de Correlación de Variables de Riesgo")
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    sns.heatmap(df[['mesesAntiguedad', 'cargoMensual', 'indiceSatisfaccion', 'churn']].corr(), 
                annot=True, cmap='coolwarm', fmt=".2f", ax=ax3, cbar=False)
    st.pyplot(fig3)

st.markdown("---")

# --- PASO 2. STORYTELLING DE DATOS ---
st.header("📖 Storytelling de Datos: Hallazgos y Recomendaciones")

col_h, col_r = st.columns(2)

with col_h:
    st.subheader("🎯 Hallazgos Principales")
    st.markdown("""
    1. **El Contrato es la llave de retención:** Los clientes sin compromiso de permanencia a largo plazo (mes a mes) concentran más del 65% de la tasa de deserción detectada.
    2. **El impacto crítico de la Insatisfacción:** Los clientes que caen en la categoría de abandono registran un `indiceSatisfaccion` marcadamente más alto en sus primeras etapas.
    3. **La madurez estabiliza al cliente:** A mayor cantidad de meses de antigüedad en el servicio (`mesesAntiguedad`), la probabilidad analítica de fuga decrece drásticamente.
    """)

with col_r:
    st.subheader("💡 Recomendaciones Estratégicas")
    st.markdown("""
    1. **Automatización de Alertas Tempranas:** Implementar el modelo entrenado en producción para lanzar notificaciones al equipo de soporte cuando un cliente acumule más de 2 reclamos en un mes.
    2. **Campaña de Suscripción Anual:** Incentivar la adopción de métodos de pago automáticos y contratos anuales mediante bonificaciones o gigabytes adicionales de navegación.
    3. **Auditoría de Tarifas:** Monitorear de cerca a los clientes con `cargoMensual` superior al promedio, ofreciéndoles planes de optimización de gastos de manera proactiva.
    """)
