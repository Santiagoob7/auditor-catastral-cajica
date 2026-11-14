"""
Componente de KPIs y Encabezado Institucional
Auditor Catastral Inteligente de Cajicá
"""

import streamlit as st
import pandas as pd


def render_header():
    """Renderiza un encabezado limpio, moderno e institucional con fondo blanco."""
    st.markdown(
        """
        <div style="background: #FFFFFF; padding: 18px 24px; border-radius: 12px; 
                    margin-bottom: 24px; border: 1px solid #E5E7EB; border-left: 6px solid #15803D;
                    box-shadow: 0 1px 4px rgba(0,0,0,0.04);">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;">
                <div>
                    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
                        <span style="background: #FEF08A; color: #854D0E; padding: 2px 8px; border-radius: 4px; font-size: 11px; font-weight: 800; letter-spacing: 0.5px;">
                            🏛️ MUNICIPIO DE CAJICÁ
                        </span>
                        <span style="color: #6B7280; font-size: 12px; font-weight: 600;">Vigencia Fiscal 2026</span>
                    </div>
                    <h2 style="color: #064E3B; margin: 2px 0 4px 0; font-size: 22px; font-weight: 800;">
                        Plataforma Ciudadana de Auditoría Predial
                    </h2>
                    <p style="color: #4B5563; margin: 0; font-size: 13.5px;">
                        Consulte si su factura presenta cobros desproporcionados frente a la Ley 1995 de 2019 y descargue su reclamación formal en PDF.
                    </p>
                </div>
                <div style="text-align: right; background: #F8FAF9; padding: 10px 16px; border-radius: 8px; border: 1px solid #E2E8F0;">
                    <div style="font-size: 11px; color: #6B7280; font-weight: 600;">Investigación y Desarrollo:</div>
                    <div style="font-size: 13px; color: #064E3B; font-weight: 800;">Santiago Buendía & Jorge Doncel</div>
                    <div style="font-size: 11px; color: #15803D; font-weight: 600;">Auditoría 100% Independiente</div>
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
