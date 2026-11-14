"""
Componente de KPIs y Encabezado Institucional
Auditor Catastral Inteligente de Cajicá
"""

import streamlit as st
import pandas as pd


def render_header():
    """Renderiza el encabezado principal de la aplicación."""
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 50%, #1E40AF 100%); 
                    padding: 24px; border-radius: 12px; margin-bottom: 24px; color: white; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px;">
                <div>
                    <span style="background: #3B82F6; color: white; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px;">
                        AUDITORÍA CATASTRAL INDEPENDIENTE • SABANA CENTRO
                    </span>
                    <h1 style="color: white; margin: 10px 0 6px 0; font-size: 28px; font-weight: 800;">
                        Auditor Catastral Inteligente de Cajicá
                    </h1>
                    <p style="color: #94A3B8; margin: 0; font-size: 14px; max-width: 800px;">
                        Sistema forense de Inteligencia Artificial para la detección de sobrecostos, inequidades y reclasificaciones erróneas en el Impuesto Predial Unificado de Cajicá.
                    </p>
                </div>
                <div style="text-align: right; background: rgba(255,255,255,0.08); padding: 10px 16px; border-radius: 8px; border: 1px solid rgba(255,255,255,0.1);">
                    <div style="font-size: 11px; color: #94A3B8; font-weight: 600;">ALCANCE DEL ESTUDIO</div>
                    <div style="font-size: 18px; color: #38BDF8; font-weight: 800;">28.500 PREDIOS</div>
                    <div style="font-size: 11px; color: #E2E8F0;">Vigencia Fiscal 2026 • 100% Local</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_global_kpis(kpis: dict):
    """Renderiza las métricas principales de impacto fiscal y social."""
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Predios en Alerta Crítica (Rojo)",
            value=f"{kpis['conteo_rojos']:,}".replace(",", "."),
            delta=f"{kpis['pct_rojos']:.1f}% del municipio",
            delta_color="inverse"
        )
        st.caption(f"**{kpis['rural_rojos']:,} predios** en veredas rurales")

    with col2:
        total_sobrecosto_b = kpis['total_sobrecosto'] / 1e9
        st.metric(
            label="Sobrecosto Total Estimado",
            value=f"${total_sobrecosto_b:,.1f} Mil Millones",
            delta=f"{kpis['pct_sobrecosto_global']:.1f}% sobre recaudo",
            delta_color="inverse"
        )
        st.caption("Frente al modelo de avalúo justo IA")

    with col3:
        st.metric(
            label="Carga Fiscal en Sector Rural",
            value=f"{kpis['pct_rural_recaudo']:.1f}%",
            delta="69.4% del recaudo municipal",
            delta_color="inverse"
        )
        st.caption("Población rural representa solo el ~35%")

    with col4:
        st.metric(
            label="Predios Consistentes (Verde)",
            value=f"{kpis['conteo_verdes']:,}".replace(",", "."),
            delta=f"{(kpis['conteo_verdes']/kpis['total_predios']*100):.1f}% validados",
            delta_color="normal"
        )
        st.caption(f"{kpis['conteo_amarillos']:,} predios en revisión preventiva")
