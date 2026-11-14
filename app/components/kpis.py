"""
Componente de KPIs y Encabezado Institucional
Auditor Catastral Inteligente de Cajicá
"""

import streamlit as st
import pandas as pd


def render_header():
    """Renderiza el encabezado principal de la aplicación con identidad municipal de Cajicá."""
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #0F4C2E 0%, #15803D 55%, #166534 100%); 
                    padding: 22px 26px; border-radius: 12px; margin-bottom: 22px; color: white; 
                    box-shadow: 0 4px 12px rgba(15, 76, 46, 0.15); border-bottom: 4px solid #EAB308;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px;">
                <div>
                    <span style="background: #FEF08A; color: #854D0E; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.5px;">
                        🏛️ AUDITORÍA CATASTRAL INDEPENDIENTE • MUNICIPIO DE CAJICÁ
                    </span>
                    <h1 style="color: white; margin: 8px 0 4px 0; font-size: 26px; font-weight: 800;">
                        Plataforma de Auditoría Predial Ciudadana
                    </h1>
                    <p style="color: #D1FAE5; margin: 0 0 6px 0; font-size: 13.5px; max-width: 820px;">
                        Herramienta técnica y pericial para la identificación de cobros desproporcionados, verificación de topes de la Ley 1995 de 2019 y generación formal de recursos administrativos.
                    </p>
                    <div style="font-size: 12px; color: #FEF08A; font-weight: 600;">
                        <i class="bi bi-person-check-fill" style="margin-right: 4px;"></i>Investigación y Desarrollo Técnico: <b>Santiago Buendía & Jorge Doncel</b>
                    </div>
                </div>
                <div style="text-align: right; background: rgba(0,0,0,0.18); padding: 12px 18px; border-radius: 10px; border: 1px solid rgba(250, 204, 21, 0.4);">
                    <div style="font-size: 11px; color: #D1FAE5; font-weight: 600;">COBERTURA MUNICIPAL</div>
                    <div style="font-size: 22px; color: #FDE047; font-weight: 900;">28.500 PREDIOS</div>
                    <div style="font-size: 11px; color: #FEF9C3;">Vigencia Fiscal 2026 • 100% Auditado</div>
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
