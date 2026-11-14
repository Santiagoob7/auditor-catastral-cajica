"""
Pantalla 1: Semáforo Territorial y Cartografía Forense de Cajicá
Visualización geoespacial con Folium y agregaciones por Vereda.
"""

import streamlit as st
import pandas as pd
import numpy as np
import folium
from folium.plugins import FastMarkerCluster, MarkerCluster
from streamlit_folium import st_folium
import plotly.express as px
import plotly.graph_objects as go
from app.utils.data_loader import load_geojson_layers, get_vereda_summary


def render_mapa_territorial(df: pd.DataFrame):
    """Renderiza la pantalla del mapa interactivo con semáforo territorial."""
    st.subheader("Semáforo Territorial: Distribución Espacial de Alertas Catastrales")
    st.markdown(
        "Explore el comportamiento del cobro predial a lo largo y ancho del municipio de Cajicá. "
        "Las alertas identifican predios con incrementos desmedidos, saltos injustificados de avalúo o inconsistencias de clasificación."
    )

    # FILTROS DINÁMICOS
    with st.container():
        fcol1, fcol2, fcol3, fcol4 = st.columns(4)

        veredas_disponibles = ["TODAS"] + sorted(df["vereda_barrio"].unique().tolist())
        with fcol1:
            vereda_sel = st.selectbox("Vereda o Sector:", veredas_disponibles, index=0)

        with fcol2:
            alerta_sel = st.selectbox(
                "Nivel de Alerta:",
                ["TODAS", "Alerta Crítica (Rojo)", "Alerta Preventiva (Amarillo)", "Consistente (Verde)"],
                index=1  # Default a Alerta Crítica para impacto inmediato
            )

        with fcol3:
            sector_sel = st.selectbox("Sector Geográfico:", ["TODOS", "RURAL", "URBANO"], index=0)

        with fcol4:
            condicion_sel = st.selectbox("Régimen de Propiedad:", ["TODAS", "NO_PH (Individual)", "PH (Condominios)"], index=0)

    # APLICACIÓN DE FILTROS
    df_filtrado = df.copy()

    if vereda_sel != "TODAS":
        df_filtrado = df_filtrado[df_filtrado["vereda_barrio"] == vereda_sel]

    if "Crítica" in alerta_sel or "Rojo" in alerta_sel:
        df_filtrado = df_filtrado[df_filtrado["semaforo_alerta"] == "ROJO"]
    elif "Preventiva" in alerta_sel or "Amarillo" in alerta_sel:
        df_filtrado = df_filtrado[df_filtrado["semaforo_alerta"] == "AMARILLO"]
    elif "Consistente" in alerta_sel or "Verde" in alerta_sel:
        df_filtrado = df_filtrado[df_filtrado["semaforo_alerta"] == "VERDE"]

    if sector_sel != "TODOS":
        df_filtrado = df_filtrado[df_filtrado["sector"] == sector_sel]

    if condicion_sel == "NO_PH (Individual)":
        df_filtrado = df_filtrado[df_filtrado["condicion_propiedad"] == "NO_PH"]
    elif condicion_sel == "PH (Condominios)":
        df_filtrado = df_filtrado[df_filtrado["condicion_propiedad"] == "PH"]

    # RESUMEN RÁPIDO DE LA SELECCIÓN
    mcol1, mcol2, mcol3, mcol4 = st.columns(4)
    with mcol1:
        st.metric("Predios Filtrados", f"{len(df_filtrado):,}".replace(",", "."))
    with mcol2:
        sobrecosto_filtro_m = df_filtrado["sobrecosto_impuesto_cop"].sum() / 1e6
        st.metric("Sobrecosto en Zona", f"${sobrecosto_filtro_m:,.0f} Millones COP")
    with mcol3:
        inc_mediano = df_filtrado["incremento_impuesto_pct"].median() if len(df_filtrado) > 0 else 0
        st.metric("Incremento Mediano", f"+{inc_mediano:.1f}%")
    with mcol4:
        anomalia_media = df_filtrado["indice_anomalia_ia"].mean() if len(df_filtrado) > 0 else 0
        st.metric("Índice de Anomalía Medio", f"{anomalia_media:.1f} / 100")

    # CONSTRUCCIÓN DEL MAPA FOLIUM
    st.markdown("---")
    map_col, stats_col = st.columns([7, 3])

    with map_col:
        # Centro geográfico de Cajicá
        cajica_lat, cajica_lon = 4.9180, -74.0270
        m = folium.Map(
            location=[cajica_lat, cajica_lon],
            zoom_start=13,
            tiles="OpenStreetMap",
            control_scale=True
        )

        # Cargar GeoJSON de Veredas
        veredas_geojson, limite_geojson = load_geojson_layers()
        if veredas_geojson:
            folium.GeoJson(
                veredas_geojson,
                name="Límites de Veredas",
                style_function=lambda feature: {
                    "fillColor": "#15803D",
                    "color": "#0B3B24",
                    "weight": 2.0,
                    "fillOpacity": 0.09,
                },
                tooltip=folium.GeoJsonTooltip(
                    fields=["NOMBRE"],
                    aliases=["Vereda:"],
                    style="font-family: Arial; font-size: 12px; font-weight: bold;"
                )
            ).add_to(m)

        # Muestreo inteligente para rendimiento óptimo
        MAX_PUNTOS_RENDER = 1200
        total_puntos = len(df_filtrado)

        if total_puntos > MAX_PUNTOS_RENDER:
            puntos_plot = df_filtrado.sample(MAX_PUNTOS_RENDER, random_state=42)
            st.info(
                f"Visualizando una muestra geoespacial de {MAX_PUNTOS_RENDER:,} predios de un total de "
                f"{total_puntos:,} para garantizar máxima fluidez interactiva. Aplique filtros por vereda para explorar el 100% de los registros."
            )
        else:
            puntos_plot = df_filtrado

        # Adición de Marcadores con Colores por Semáforo
        for _, row in puntos_plot.iterrows():
            semaforo = row["semaforo_alerta"]
            if semaforo == "ROJO":
                color = "#DC2626"
                fill_color = "#EF4444"
                radius = 5
            elif semaforo == "AMARILLO":
                color = "#D97706"
                fill_color = "#F59E0B"
                radius = 4
            else:
                color = "#15803D"
                fill_color = "#22C55E"
                radius = 3.5

            popup_html = f"""
            <div style="font-family: Arial, sans-serif; width: 260px; font-size: 12px;">
                <h4 style="margin: 0 0 6px 0; color: #0B3B24;"><b>Predio: {row['codigo_predial_npn'][:16]}...</b></h4>
                <div style="background: {'#FEE2E2' if semaforo=='ROJO' else ('#FEF3C7' if semaforo=='AMARILLO' else '#DCFCE7')}; 
                            padding: 4px 8px; border-radius: 4px; font-weight: bold; color: {color}; margin-bottom: 6px;">
                    ESTADO: {semaforo} (Inconsistencia: {row['indice_anomalia_ia']:.1f}/100)
                </div>
                <b>Vereda:</b> {row['vereda_barrio']} ({row['sector']})<br/>
                <b>Destino:</b> {row['destino_economico_asignado']}<br/>
                <b>Avalúo Facturado:</b> ${row['avaluo_catastral_actual']:,.0f} COP<br/>
                <b>Tasación Justa:</b> ${row['avaluo_esperado_ia']:,.0f} COP<br/>
                <b>Impuesto Facturado:</b> ${row['impuesto_liquidado_actual']:,.0f} COP<br/>
                <b>Impuesto Justo:</b> ${row['impuesto_esperado_ia']:,.0f} COP<br/>
                <hr style="margin: 6px 0;"/>
                <span style="color: #DC2626; font-weight: bold;">Sobrecosto: +${row['sobrecosto_impuesto_cop']:,.0f} COP (+{row['desviacion_avaluo_ia_pct']:.1f}%)</span><br/>
                <small style="color: #64748B;">{row['justificacion_ia']}</small>
            </div>
            """

            folium.CircleMarker(
                location=[row["latitud"], row["longitud"]],
                radius=radius,
                color=color,
                fill=True,
                fill_color=fill_color,
                fill_opacity=0.8,
                weight=1,
                popup=folium.Popup(popup_html, max_width=280)
            ).add_to(m)

        st_folium(m, width="100%", height=560, returned_objects=[])

    with stats_col:
        st.markdown("#### Distribución de Inequidad Fiscal")

        # Gráfico Donut de Semáforo en la selección
        conteos_sem = df_filtrado["semaforo_alerta"].value_counts()
        fig_donut = px.pie(
            values=conteos_sem.values,
            names=conteos_sem.index,
            color=conteos_sem.index,
            color_discrete_map={"ROJO": "#DC2626", "AMARILLO": "#F59E0B", "VERDE": "#16A34A"},
            hole=0.45,
            title="Distribución de Alertas"
        )
        fig_donut.update_layout(
            margin=dict(l=10, r=10, t=35, b=10),
            height=240,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.2)
        )
        st.plotly_chart(fig_donut, use_container_width=True)

        # Gráfico de Barras: Sobrecosto por Vereda
        top_veredas = df.groupby("vereda_barrio")["sobrecosto_impuesto_cop"].sum().reset_index()
        top_veredas["sobrecosto_mm"] = (top_veredas["sobrecosto_impuesto_cop"] / 1e6).round(1)
        top_veredas = top_veredas.sort_values(by="sobrecosto_mm", ascending=True)

        fig_bar = px.bar(
            top_veredas,
            x="sobrecosto_mm",
            y="vereda_barrio",
            orientation="h",
            title="Sobrecosto por Vereda (Millones $)",
            text="sobrecosto_mm",
            color="sobrecosto_mm",
            color_continuous_scale="Reds"
        )
        fig_bar.update_layout(
            margin=dict(l=10, r=10, t=35, b=10),
            height=280,
            coloraxis_showscale=False,
            xaxis_title="Millones COP",
            yaxis_title=""
        )
        fig_bar.update_traces(texttemplate='$%{text}M', textposition='outside')
        st.plotly_chart(fig_bar, use_container_width=True)

    # TABLA RESUMEN POR VEREDA
    st.markdown("#### Matriz Forense de Inconsistencias por Vereda (Criterios IAAO)")
    summary_veredas = get_vereda_summary(df)
    
    # Formateo estético para la tabla
    summary_disp = summary_veredas.copy()
    summary_disp.columns = [
        "Vereda / Barrio", "Total Predios", "Predios en Alerta Roja", 
        "Sobrecosto Total ($ COP)", "Alza Mediana (%)", "Índice Anomalía (0-100)",
        "Tasa Alerta Roja (%)", "Sobrecosto Medio / Predio ($)"
    ]
    summary_disp["Sobrecosto Total ($ COP)"] = summary_disp["Sobrecosto Total ($ COP)"].apply(lambda x: f"${x:,.0f} COP".replace(",", "."))
    summary_disp["Sobrecosto Medio / Predio ($)"] = summary_disp["Sobrecosto Medio / Predio ($)"].apply(lambda x: f"${x:,.0f} COP".replace(",", "."))
    summary_disp["Alza Mediana (%)"] = summary_disp["Alza Mediana (%)"].apply(lambda x: f"+{x:.1f}%")
    summary_disp["Tasa Alerta Roja (%)"] = summary_disp["Tasa Alerta Roja (%)"].apply(lambda x: f"{x:.1f}%")
    summary_disp["Índice Anomalía (0-100)"] = summary_disp["Índice Anomalía (0-100)"].round(1)

    st.dataframe(summary_disp, use_container_width=True, hide_index=True)

    # BOTÓN DE DESCARGA DE PREDIOS FILTRADOS
    csv_data = df_filtrado.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label=f"Exportar Registros Filtrados ({len(df_filtrado):,} Predios - CSV)",
        data=csv_data,
        file_name=f"predios_auditados_cajica_{vereda_sel.lower()}.csv",
        mime="text/csv"
    )
