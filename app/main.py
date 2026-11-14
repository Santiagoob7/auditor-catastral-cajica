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
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inyección de estilos CSS y Bootstrap Icons (Colores Institucionales de Cajicá: Verde y Oro)
st.markdown(
    """
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
    <style>
    /* Estilos globales */
    .main {
        background-color: #FBFDFB;
    }
    .stMetric {
        background: #FFFFFF;
        padding: 14px 18px;
        border-radius: 10px;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #15803D;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .stMetric label {
        color: #374151 !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }
    .stMetric div[data-testid="stMetricValue"] {
        color: #064E3B !important;
        font-weight: 800 !important;
    }
    /* Estilo de la barra lateral institucional verde Cajicá */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0B3B24 0%, #0F4C2E 100%);
        color: #ECFDF5;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] span {
        color: #D1FAE5 !important;
    }
    /* Botones primarios en verde y acento amarillo */
    button[kind="primary"] {
        background-color: #15803D !important;
        color: white !important;
        border: 1px solid #CA8A04 !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        box-shadow: 0 2px 4px rgba(0,0,0,0.08) !important;
    }
    button[kind="primary"]:hover {
        background-color: #166534 !important;
        border-color: #EAB308 !important;
    }
    /* Links y acentos */
    a {
        color: #15803D !important;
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

    # BARRA LATERAL INSTITUCIONAL (VERDE Y AMARILLO CAJICÁ)
    with st.sidebar:
        st.markdown(
            """
            <div style="text-align: center; padding: 10px 0 16px 0;">
                <div style="font-size: 32px; margin-bottom: 4px; color: #FACC15;"><i class="bi bi-shield-check"></i></div>
                <h3 style="color: #FFFFFF; margin: 4px 0 2px 0; font-size: 17px; font-weight: 800; letter-spacing: 0.5px;">AUDITORÍA PREDIAL</h3>
                <span style="color: #FDE047; font-size: 11px; font-weight: 700; letter-spacing: 1px;">MUNICIPIO DE CAJICÁ</span>
                <div style="width: 40px; height: 3px; background: #FACC15; margin: 8px auto 0 auto; border-radius: 2px;"></div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")
        menu = st.radio(
            "Módulos de Consulta:",
            [
                "1. Semáforo Territorial y Cartografía Municipal",
                "2. Consultar Mi Predio (Auditoría Individual)",
                "3. Simulador de Impacto Presupuestal y Equidad Fiscal",
                "4. Generador de Dictamen Pericial (PDF)",
                "5. Metodología Técnica y Fundamentos Legales"
            ],
            index=0
        )

        st.markdown("---")
        st.markdown("**Balance General Municipal:**")
        st.markdown(
            f"""
            - **Predios Auditados:** {kpis['total_predios']:,}  
            - **En Alerta Crítica:** <span style="color: #F87171; font-weight:bold;">{kpis['conteo_rojos']:,} ({kpis['pct_rojos']:.1f}%)</span>  
            - **Sobrecosto Acumulado:** ${kpis['total_sobrecosto']/1e9:,.1f} Mil Millones  
            - **Carga Fiscal en el Campo:** <span style="color: #FDE047; font-weight:bold;">{kpis['pct_rural_recaudo']:.1f}%</span>  
            - **Metodología:** Estándares IAAO & Ley 1995  
            """.replace(",", "."),
            unsafe_allow_html=True
        )

        st.markdown("---")
        st.markdown(
            """
            <div style="font-size: 11px; color: #D1FAE5; text-align: center; border-top: 1px solid rgba(255,255,255,0.15); padding-top: 12px; margin-top: 10px;">
                <span style="color: #FDE047; font-weight: 700; font-size: 12px;">Auditoría Ciudadana Independiente</span><br/>
                Investigación y Desarrollo:<br/>
                <b style="color: #FFFFFF; font-size: 12px;">Santiago Buendía & Jorge Doncel</b><br/>
                <span style="color: #A7F3D0; font-size: 10px;">Cajicá, Cundinamarca • Vigencia 2026</span>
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
