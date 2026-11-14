import os
import sys

# Asegurar que el directorio raíz del proyecto esté en el path de Python
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import streamlit as st
import pandas as pd
import numpy as np

# Configuración de página
st.set_page_config(
    page_title="Auditor Catastral Independiente | Cajicá",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inyección de estilos CSS y Bootstrap Icons
st.markdown(
    """
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
    <style>
    /* Estilos globales */
    .main {
        background-color: #F8FAFC;
    }
    .stMetric {
        background: #FFFFFF;
        padding: 14px 18px;
        border-radius: 10px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .stMetric label {
        color: #475569 !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }
    .stMetric div[data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-weight: 800 !important;
    }
    /* Estilo de la barra lateral */
    [data-testid="stSidebar"] {
        background-color: #0F172A;
        color: #F1F5F9;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span {
        color: #CBD5E1 !important;
    }
    /* Botones primarios */
    button[kind="primary"] {
        background-color: #1E3A8A !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
    }
    button[kind="primary"]:hover {
        background-color: #1D4ED8 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Importación de utilidades y componentes
from app.utils.data_loader import load_catastral_data, get_global_kpis
from app.components.kpis import render_header, render_global_kpis
from app.components.mapa_territorial import render_mapa_territorial
from app.components.auditor_predio import render_auditor_predio
from app.components.simulador_fiscal import render_simulador_fiscal
from app.components.generador_pdf import render_generador_pdf


def render_metodologia():
    """Pantalla 5: Documentación de la metodología matemática y técnica."""
    st.subheader("Fundamento Técnico, Metodología Forense y Modelos de Inteligencia Artificial")
    st.markdown(
        """
        Esta plataforma de auditoría catastral fue diseñada con estricto apego a estándares 
        internacionales de valuación masiva (**IAAO - International Association of Assessing Officers**) 
        y el marco normativo colombiano (Ley 1995 de 2019, LADM-COL SINIC V1.0 y Acuerdo Municipal 12 de 2020).
        """
    )

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("#### Arquitectura del Motor Dual de Inteligencia Artificial")
        st.markdown(
            """
            1. **Motor Predictivo de Avalúo Justo (XGBoost Regressor):**
               - Calibrado con el 81.7% de predios consistentes del municipio para aprender la relación legítima entre área de terreno, área construida, estrato y localización veredal.
               - Métrica de precisión: **R² = 0.9744** y **MAPE = 9.04%**, garantizando un avalúo objetivo y libre de sesgos de revalorización desmedida.
            
            2. **Deep Autoencoder Neuronal (PyTorch):**
               - Red neuronal profunda (64 → 32 → 16 → 32 → 64 neuronas) optimizada para comprimir y reconstruir el vector morfológico-tributario.
               - El error cuadrático de reconstrucción ($L_2$) genera el **Índice de Anomalía Catastral (0 a 100)**, detectando distorsiones multivariadas que escapan a los filtros tradicionales.
            
            3. **Explicabilidad Forense (SHAP):**
               - Descompone la contribución individual de cada variable al incremento del cobro, permitiendo a los jueces, veedores y ciudadanos conocer con precisión matemática la causa de la anomalía.
            """
        )

    with c2:
        st.markdown("#### Marco Legal Invocado y Estándares IAAO")
        st.markdown(
            """
            1. **Ley 1995 de 2019 (Artículo 2):**
               - Establece un límite infranqueable al incremento del Impuesto Predial Unificado: máximo el IPC + 8 puntos porcentuales, o **máximo 50% para predios rurales y estratos 1 y 2**.
               - Cualquier facturación que exceda este límite carece de validez jurídica.
            
            2. **Estándares IAAO (Equidad Tributaria):**
               - **Coeficiente de Dispersión (COD):** En Cajicá rural oscila entre **44.2% y 47.9%**, superando ampliamente el estándar internacional máximo del 20.0%, probando formalmente la inequidad horizontal.
               - **Diferencial Relacionado con el Precio (PRD = 1.09):** Demuestra regresividad vertical (los predios de menores recursos tributan proporcionalmente más que los grandes condominios).
            
            3. **Acuerdo Municipal 12 de 2020 (Concejo de Cajicá):**
               - Establece las tarifas por mil aplicables según destino y estrato, las sobretasas a la CAR (1.5‰) y cuerpo de bomberos (7.0%).
            """
        )

    st.markdown("---")
    st.info(
        "Responsabilidad Académica: Proyecto desarrollado por estudiante de Ingeniería Informática "
        "de la Universidad de La Sabana, como aporte científico y tecnológico para la defensa del patrimonio rural "
        "y la justicia tributaria en el municipio de Cajicá, Cundinamarca."
    )


def main():
    # Cargar base de datos auditada
    try:
        df = load_catastral_data()
    except Exception as e:
        st.error(f"Error cargando los datos catastrales: {e}")
        st.stop()

    kpis = get_global_kpis(df)

    # BARRA LATERAL INSTITUCIONAL
    with st.sidebar:
        st.markdown(
            """
            <div style="text-align: center; padding: 10px 0 20px 0;">
                <div style="font-size: 28px; margin-bottom: 6px;"><i class="bi bi-bank" style="color: #38BDF8;"></i></div>
                <h3 style="color: white; margin: 4px 0; font-size: 18px; font-weight: 800;">AUDITOR CATASTRAL</h3>
                <span style="color: #38BDF8; font-size: 11px; font-weight: 700; letter-spacing: 0.5px;">SABANA CENTRO • CAJICÁ</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")
        menu = st.radio(
            "Módulos del Sistema:",
            [
                "1. Semáforo Territorial y Cartografía Forense",
                "2. Consultar Mi Predio (Auditoría Individual)",
                "3. Simulador de Impacto Presupuestal y Equidad Fiscal",
                "4. Generador de Dictamen Pericial (PDF)",
                "5. Metodología Forense y Modelos de Inteligencia Artificial"
            ],
            index=0
        )

        st.markdown("---")
        st.markdown("**Síntesis Forense Municipal:**")
        st.markdown(
            f"""
            - **Predios Auditados:** {kpis['total_predios']:,}  
            - **En Alerta Crítica:** {kpis['conteo_rojos']:,} ({kpis['pct_rojos']:.1f}%)  
            - **Sobrecosto Acumulado:** ${kpis['total_sobrecosto']/1e9:,.1f} Mil Millones  
            - **Carga Fiscal Rural:** {kpis['pct_rural_recaudo']:.1f}% del total  
            - **Motores Analíticos:** XGBoost + Autoencoder PyTorch  
            """.replace(",", ".")
        )

        st.markdown("---")
        st.markdown(
            """
            <div style="font-size: 11px; color: #94A3B8; text-align: center;">
                <b>Facultad de Ingeniería</b><br/>
                Universidad de La Sabana<br/>
                Vigencia 2026 • Localhost
            </div>
            """,
            unsafe_allow_html=True
        )

    # ENCABEZADO Y KPIS PRINCIPALES
    render_header()
    render_global_kpis(kpis)

    # ENRUTADOR DE VISTAS
    if "1. Semáforo Territorial" in menu:
        render_mapa_territorial(df)
    elif "2. Consultar Mi Predio" in menu:
        render_auditor_predio(df)
    elif "3. Simulador de Impacto" in menu:
        render_simulador_fiscal(df)
    elif "4. Generador de Dictamen" in menu:
        render_generador_pdf(df)
    elif "5. Metodología" in menu:
        render_metodologia()


if __name__ == "__main__":
    main()
