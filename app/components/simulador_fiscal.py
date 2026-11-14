"""
Pantalla 3: Simulador de Políticas Fiscales para el Concejo Municipal de Cajicá
Herramienta de toma de decisiones para modelar acuerdos municipales de alivio tributario.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from app.utils.pdf_builder import format_cop


def render_simulador_fiscal(df: pd.DataFrame):
    """Renderiza el simulador interactivo de políticas tributarias municipales."""
    st.subheader("Simulador de Impacto Presupuestal y Equidad Fiscal Municipal")
    st.markdown(
        "Herramienta analítica para modelar escenarios de alivio tributario, evaluación de recaudo "
        "y sostenibilidad del Estatuto de Rentas del municipio de Cajicá."
    )

    # PREPARACIÓN DE BASES
    recaudo_base_actual = df["impuesto_liquidado_actual"].sum()
    rural_mask = df["sector"] == "RURAL"
    urbano_social_mask = (df["sector"] == "URBANO") & (df["estrato"].isin([1, 2, 3]))
    lujo_mask = (df["sector"] == "URBANO") & (df["estrato"].isin([5, 6])) & (df["condicion_propiedad"] == "PH")

    # CONTROLES Y ESCENARIOS POLÍTICOS
    st.markdown("#### Parámetros de Política Fiscal a Simular")

    scol1, scol2 = st.columns([6, 4])

    with scol2:
        st.markdown("**Escenarios Preconfigurados:**")
        escenario = st.radio(
            "Seleccione un escenario base:",
            [
                "1. Personalizado (Ajuste libre)",
                "2. Cumplimiento Estricto Ley 1995 (Tope 50% Rural)",
                "3. Plan Integral de Justicia Campesina y Equidad",
                "4. Congelamiento Total de Incrementos Anómalos"
            ],
            index=2
        )

    with scol1:
        # Valores por defecto según escenario
        if escenario == "2. Cumplimiento Estricto Ley 1995 (Tope 50% Rural)":
            def_tope_rural = 50
            def_restituir_dest = False
            def_tope_urbano = 100
            def_compensacion_lujo = 0.0
        elif escenario == "3. Plan Integral de Justicia Campesina y Equidad":
            def_tope_rural = 50
            def_restituir_dest = True
            def_tope_urbano = 40
            def_compensacion_lujo = 1.5
        elif escenario == "4. Congelamiento Total de Incrementos Anómalos":
            def_tope_rural = 15
            def_restituir_dest = True
            def_tope_urbano = 20
            def_compensacion_lujo = 2.0
        else:
            def_tope_rural = 50
            def_restituir_dest = True
            def_tope_urbano = 40
            def_compensacion_lujo = 1.0

        pcol1, pcol2 = st.columns(2)
        with pcol1:
            tope_rural = st.slider(
                "Tope Máximo Incremento Rural (%):",
                min_value=10, max_value=150, value=def_tope_rural, step=5,
                help="Límite máximo que puede subir el impuesto rural respecto a 2025. Ley 1995 estipula 50%."
            )
            restituir_destino = st.toggle(
                "Restituir Tarifa Agropecuaria Legítima (4.5 por mil)",
                value=def_restituir_dest,
                help="Regresa los predios agropecuarios reclasificados artificialmente a la tarifa legal de 4.5 por mil."
            )

        with pcol2:
            tope_urbano_social = st.slider(
                "Tope Máximo Urbano Estratos 1-3 (%):",
                min_value=10, max_value=150, value=def_tope_urbano, step=5,
                help="Protección a barrios populares y clase media trabajadora de Cajicá."
            )
            compensacion_lujo = st.slider(
                "Ajuste Compensatorio Predios de Renta Alta (Estrato 5-6) (por mil):",
                min_value=0.0, max_value=3.0, value=float(def_compensacion_lujo), step=0.5,
                help="Sobretasa de equidad tributaria en milaje para condominios de alta renta (Estratos 5-6)."
            )

    # MOTOR DE CÁLCULO DE LA SIMULACIÓN
    df_sim = df.copy()

    # Impuesto base simulado inicia con el actual
    df_sim["impuesto_simulado"] = df_sim["impuesto_liquidado_actual"].copy()

    # 1. Aplicación de Restitución de Destino Agropecuario
    if restituir_destino:
        mask_reclasificados = (df_sim["destino_economico_asignado"] != df_sim["destino_economico_original"]) & rural_mask
        # Se liquida con tarifa agropecuaria legítima (4.5‰)
        df_sim.loc[mask_reclasificados, "impuesto_simulado"] = (
            df_sim.loc[mask_reclasificados, "avaluo_esperado_ia"] * 0.0045 * 1.07 + 
            df_sim.loc[mask_reclasificados, "avaluo_esperado_ia"] * 0.0015
        )

    # 2. Aplicación de Tope Rural
    tope_factor_rural = 1.0 + (tope_rural / 100.0)
    techo_rural = df_sim["impuesto_liquidado_anterior"] * tope_factor_rural
    df_sim.loc[rural_mask, "impuesto_simulado"] = np.minimum(
        df_sim.loc[rural_mask, "impuesto_simulado"],
        techo_rural[rural_mask]
    )

    # 3. Aplicación de Tope Urbano Social (Estratos 1-3)
    tope_factor_urb = 1.0 + (tope_urbano_social / 100.0)
    techo_urb = df_sim["impuesto_liquidado_anterior"] * tope_factor_urb
    df_sim.loc[urbano_social_mask, "impuesto_simulado"] = np.minimum(
        df_sim.loc[urbano_social_mask, "impuesto_simulado"],
        techo_urb[urbano_social_mask]
    )

    # 4. Compensación Progresiva en Condominios de Alto Valor
    if compensacion_lujo > 0:
        incremento_milaje = compensacion_lujo / 1000.0
        df_sim.loc[lujo_mask, "impuesto_simulado"] += df_sim.loc[lujo_mask, "avaluo_catastral_actual"] * incremento_milaje

    # RESULTADOS AGREGADOS
    recaudo_simulado_total = df_sim["impuesto_simulado"].sum()
    diferencia_fiscal = recaudo_simulado_total - recaudo_base_actual
    pct_cambio_recaudo = (diferencia_fiscal / recaudo_base_actual) * 100

    # Alivio social a predios que pagan menos
    alivios = np.maximum(0, df["impuesto_liquidado_actual"] - df_sim["impuesto_simulado"])
    familias_aliviadas = int((alivios > 1000).sum())
    total_alivio_social = alivios.sum()
    alivio_promedio_familia = total_alivio_social / familias_aliviadas if familias_aliviadas > 0 else 0

    # RENDERIZADO DE RESULTADOS DE IMPACTO
    st.markdown("---")
    st.markdown("#### 🎯 Balance Fiscal y Social del Escenario")

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.metric(
            label="Recaudo Municipal Simulado",
            value=f"${recaudo_simulado_total/1e9:,.2f} Mil M.",
            delta=f"{pct_cambio_recaudo:+.1f}% vs Recaudo Actual",
            delta_color="normal" if abs(pct_cambio_recaudo) < 5 else ("inverse" if pct_cambio_recaudo < 0 else "normal")
        )
        st.caption(f"Actual: **${recaudo_base_actual/1e9:,.2f} Mil Millones**")

    with k2:
        st.metric(
            label="Alivio Social Entregado",
            value=f"${total_alivio_social/1e9:,.2f} Mil M.",
            delta=f"{familias_aliviadas:,} familias beneficiadas".replace(",", "."),
            delta_color="normal"
        )
        st.caption("Ahorro directo en el bolsillo ciudadano")

    with k3:
        st.metric(
            label="Alivio Medio por Familia",
            value=f"${alivio_promedio_familia:,.0f} COP",
            delta="Ahorro anual",
            delta_color="normal"
        )
        st.caption(f"En {familias_aliviadas:,} hogares protegidos")

    with k4:
        # Indicador de viabilidad presupuestal
        if abs(pct_cambio_recaudo) <= 5.0:
            viabilidad = "ALTA VIABILIDAD"
            viab_desc = "Presupuesto equilibrado (±5%)"
        elif pct_cambio_recaudo > 5.0:
            viabilidad = "SUPERÁVIT"
            viab_desc = "Genera recaudo adicional"
        else:
            viabilidad = "AJUSTE MODERADO"
            viab_desc = "Requiere fondo de contingencia"

        st.metric(
            label="Sostenibilidad Presupuestal",
            value=viabilidad,
            delta=viab_desc,
            delta_color="normal"
        )
        st.caption("Municipio de Cajicá")

    # GRÁFICOS DE IMPACTO COMPARATIVO
    st.markdown("---")
    gcol1, gcol2 = st.columns([6, 4])

    with gcol1:
        st.markdown("##### Comparativa de Recaudo por Vereda (Facturado vs. Simulado)")
        veredas_agg = df.groupby("vereda_barrio")["impuesto_liquidado_actual"].sum().reset_index()
        veredas_agg["impuesto_simulado"] = df_sim.groupby("vereda_barrio")["impuesto_simulado"].sum().values

        veredas_agg["actual_mm"] = (veredas_agg["impuesto_liquidado_actual"] / 1e6).round(1)
        veredas_agg["simulado_mm"] = (veredas_agg["impuesto_simulado"] / 1e6).round(1)

        fig_v = go.Figure()
        fig_v.add_trace(go.Bar(
            name="Recaudo Facturado 2026",
            x=veredas_agg["vereda_barrio"],
            y=veredas_agg["actual_mm"],
            marker_color="#DC2626"
        ))
        fig_v.add_trace(go.Bar(
            name="Recaudo con Alivio Simulado",
            x=veredas_agg["vereda_barrio"],
            y=veredas_agg["simulado_mm"],
            marker_color="#2563EB"
        ))

        fig_v.update_layout(
            barmode="group",
            height=320,
            margin=dict(l=20, r=20, t=30, b=20),
            yaxis_title="Millones COP",
            xaxis_title="",
            legend=dict(orientation="h", yanchor="bottom", y=-0.25)
        )
        st.plotly_chart(fig_v, use_container_width=True)

    with gcol2:
        st.markdown("##### Distribución del Alivio en el Territorio")
        alivios_df = pd.DataFrame({
            "vereda": df["vereda_barrio"],
            "alivio_cop": alivios
        }).groupby("vereda").sum().reset_index()
        alivios_df["alivio_mm"] = (alivios_df["alivio_cop"] / 1e6).round(1)
        alivios_df = alivios_df[alivios_df["alivio_mm"] > 0].sort_values(by="alivio_mm", ascending=False)

        fig_aliv = px.pie(
            alivios_df,
            values="alivio_mm",
            names="vereda",
            hole=0.4,
            title="Participación de Veredas en el Alivio Total"
        )
        fig_aliv.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=35, b=10),
            legend=dict(orientation="h", yanchor="bottom", y=-0.25)
        )
        st.plotly_chart(fig_aliv, use_container_width=True)

    # CONCLUSIÓN TÉCNICA Y POLÍTICA
    st.markdown("---")
    st.markdown("#### Dictamen Técnico de Sostenibilidad Presupuestal")
    st.success(
        f"""
        **Conclusión Demostrada:**  
        Es técnicamente posible proteger a **{familias_aliviadas:,} familias** campesinas y vulnerables de Cajicá, 
        inyectando **${total_alivio_social/1e9:,.2f} Mil Millones de pesos** de alivio directo en su economía, 
        manteniendo la estabilidad de las finanzas del municipio con una variación neta de solo el **{pct_cambio_recaudo:+.1f}%**, 
        compensada a través de un esquema progresivo de justicia tributaria (Ley 1995 de 2019).
        """
    )
