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
    page_title="Auditoría Predial Ciudadana | Cajicá",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inyección de estilos CSS (Forzar fondo blanco total y eliminar saturación)
st.markdown(
    """
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
    <style>
    /* FORZAR FONDO BLANCO EN TODA LA APLICACIÓN (Cero fondo negro) */
    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"], [data-testid="stToolbar"], .main, section.main {
        background-color: #FFFFFF !important;
        color: #1F2937 !important;
    }
    /* Barra lateral limpia y clara */
    [data-testid="stSidebar"], [data-testid="stSidebar"] > div:first-child {
        background-color: #F8FAF9 !important;
        border-right: 1px solid #E5E7EB !important;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #064E3B !important;
    }
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label, [data-testid="stSidebar"] div {
        color: #374151 !important;
    }
    /* Métricas limpias */
    .stMetric {
        background-color: #FFFFFF !important;
        padding: 12px 16px !important;
        border-radius: 8px !important;
        border: 1px solid #E5E7EB !important;
        border-left: 4px solid #15803D !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.03) !important;
    }
    .stMetric label {
        color: #4B5563 !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }
    .stMetric div[data-testid="stMetricValue"] {
        color: #064E3B !important;
        font-weight: 800 !important;
        font-size: 1.35rem !important;
        white-space: normal !important;
        line-height: 1.2 !important;
    }
    /* Botones primarios en verde Cajicá */
    button[kind="primary"] {
        background-color: #15803D !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        padding: 10px 20px !important;
        box-shadow: 0 2px 4px rgba(21, 128, 61, 0.2) !important;
    }
    button[kind="primary"]:hover {
        background-color: #166534 !important;
        color: #FFFFFF !important;
    }
    /* Textos y títulos siempre oscuros y legibles */
    h1, h2, h3, h4, p, span {
        color: #1F2937 !important;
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
        "Iniciativa de Auditoría Ciudadana: Proyecto de investigación técnica y ciencia de datos desarrollado por "
        "**Santiago Buendía** y **Jorge Doncel**, como aporte a la defensa del patrimonio familiar, la transparencia "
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

    # BARRA LATERAL LIMPIA E INSTITUCIONAL
    with st.sidebar:
        st.markdown(
            """
            <div style="text-align: center; padding: 10px 0 16px 0; border-bottom: 1px solid #E5E7EB; margin-bottom: 16px;">
                <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#15803D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="margin-bottom: 4px; display: inline-block;">
                    <path d="M3 21h18M3 10h18M5 10v11M19 10v11M9 10v11M15 10v11M12 2L2 7h20L12 2z"/>
                </svg>
                <h3 style="color: #064E3B; margin: 2px 0; font-size: 16px; font-weight: 800; letter-spacing: 0.5px;">AUDITORÍA PREDIAL</h3>
                <span style="background: #FEF08A; color: #854D0E; font-size: 11px; font-weight: 800; padding: 2px 8px; border-radius: 4px;">CAJICÁ • 2026</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        menu = st.radio(
            "Seleccione qué desea hacer:",
            [
                "Consultar Mi Predio y Descargar PDF",
                "Mapa y Semáforo Veredal",
                "Balance Municipal y Simulador",
                "Fundamentos Legales"
            ],
            index=0
        )

        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown(
            """
            <div style="font-size: 11px; color: #6B7280; text-align: center; border-top: 1px solid #E5E7EB; padding-top: 14px;">
                <span style="font-weight: 700; color: #374151;">Veeduría Ciudadana Cajicá</span><br/>
                Investigación y Desarrollo:<br/>
                <b style="color: #064E3B; font-size: 12px;">Santiago Buendía & Jorge Doncel</b><br/>
                <span style="color: #9CA3AF; font-size: 10px;">Vigencia Fiscal 2026</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    # ENCABEZADO LIMPIO
    render_header()

    # ENRUTADOR DE VISTAS (Limpio y directo al grano)
    if "Consultar Mi Predio" in menu:
        render_auditor_predio(df)
    elif "Mapa" in menu:
        render_mapa_territorial(df)
    elif "Balance Municipal" in menu:
        st.subheader("Balance Forense Municipal y Simulador Presupuestal")
        st.markdown("Auditoría general sobre los **28.500 predios** de Cajicá y proyección de alivio fiscal.")
        render_global_kpis(kpis)
        st.markdown("---")
        render_simulador_fiscal(df)
    elif "Fundamentos" in menu:
        render_metodologia()


if __name__ == "__main__":
    main()
