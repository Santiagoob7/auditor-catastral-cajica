"""
Pantalla 4: Generador Masivo e Individual de Reclamaciones Catastrales en PDF
Herramienta ciudadana y para veedurías para la emisión formal de recursos.
"""

import streamlit as st
import pandas as pd
from app.utils.pdf_builder import generate_audit_pdf, format_cop


def render_generador_pdf(df: pd.DataFrame):
    """Renderiza el generador y gestor de reclamaciones técnicas en PDF."""
    st.subheader("Generador de Dictámenes Periciales y Recursos Administrativos")
    st.markdown(
        "Emita el dictamen técnico pericial oficial en formato PDF para cualquier predio de Cajicá, estructurado "
        "bajo la investigación de **Santiago Buendía y Jorge Doncel**. Este documento cuenta con validez legal fundamentada "
        "en la Ley 1995 de 2019, el Código Contencioso Administrativo (CPACA) y la Resolución IGAC 1040 de 2023."
    )

    # GUÍA DE ATENCIÓN CIUDADANA (RUTA DEL RECLAMO)
    with st.expander("Procedimiento Formal de Radicación Administrativa (5 Pasos)", expanded=True):
        st.markdown(
            """
            1. **Identifique su predio:** Ingrese el Código Predial Nacional (NPN de 30 dígitos) que figura en su factura de predial.
            2. **Descargue el Dictamen Pericial:** Presione el botón de descarga para obtener su expediente en PDF con la firma pericial algorítmica.
            3. **Firme el documento:** Imprima dos copias, firme y complete sus datos de contacto y número de cédula.
            4. **Anexe soportes básicos:** Adjunte copia simple de la factura predial 2025 y de la factura 2026 para demostrar el incremento porcentual.
            5. **Radique ante la autoridad:** Radique en la ventanilla única de la **Alcaldía Municipal de Cajicá** o remita por correo electrónico formal a `hacienda@cajica.gov.co` con copia a la Personería Municipal (`personeria@cajica.gov.co`).
            """
        )

    # SELECTOR DE PREDIO
    st.markdown("---")
    st.markdown("#### Búsqueda e Individualización del Inmueble")

    fcol1, fcol2, fcol3 = st.columns([4, 4, 4])

    with fcol1:
        veredas = ["TODAS"] + sorted(df["vereda_barrio"].unique().tolist())
        v_sel = st.selectbox("Filtrar por Vereda:", veredas, index=0, key="pdf_vereda")

    with fcol2:
        solo_rojos = st.checkbox("Mostrar únicamente predios en Alerta Crítica", value=True)

    df_pdf = df.copy()
    if v_sel != "TODAS":
        df_pdf = df_pdf[df_pdf["vereda_barrio"] == v_sel]
    if solo_rojos:
        df_pdf = df_pdf[df_pdf["semaforo_alerta"] == "ROJO"]

    # Ordenar por sobrecosto descendente
    df_pdf = df_pdf.sort_values(by="sobrecosto_impuesto_cop", ascending=False)

    with fcol3:
        opciones_predios = {
            f"{row['codigo_predial_npn'][:16]}... | {row['vereda_barrio']} | +{format_cop(row['sobrecosto_impuesto_cop'])}": row['codigo_predial_npn']
            for _, row in df_pdf.head(200).iterrows()
        }
        if len(opciones_predios) > 0:
            predio_label = st.selectbox("Seleccione el predio de la lista:", list(opciones_predios.keys()))
            npn_sel = opciones_predios[predio_label]
            row_sel = df_pdf[df_pdf["codigo_predial_npn"] == npn_sel].iloc[0]
        else:
            st.warning("No hay predios que coincidan con los filtros seleccionados.")
            return

    # VISTA PREVIA DEL DICTAMEN
    st.markdown("---")
    st.markdown(f"#### Resumen Pericial del Expediente `{row_sel['codigo_predial_npn']}`")

    pcol1, pcol2 = st.columns([6, 4])

    with pcol1:
        st.markdown(
            f"""
            - **Ubicación:** Vereda {row_sel['vereda_barrio']} ({row_sel['sector']})
            - **Estrato:** Estrato {row_sel['estrato']} | **Condición:** {row_sel['condicion_propiedad']}
            - **Área Terreno:** {row_sel['area_terreno_m2']:,.1f} m² | **Área Construida:** {row_sel['area_construida_m2']:,.1f} m²
            - **Destino Asignado:** `{row_sel['destino_economico_asignado']}` (Vocación real: `{row_sel['destino_economico_original']}`)
            - **Nivel de Alerta:** **{row_sel['semaforo_alerta']}** (Índice de Inconsistencia: {row_sel['indice_anomalia_ia']:.1f}/100)
            - **Diagnóstico Técnico:** *{row_sel['justificacion_ia']}*
            """
        )

    with pcol2:
        st.markdown(
            f"""
            | Concepto | Facturado 2026 | Tasación Justa | Exceso Cobrado |
            | :--- | :--- | :--- | :--- |
            | **Avalúo** | {format_cop(row_sel['avaluo_catastral_actual'])} | {format_cop(row_sel['avaluo_esperado_ia'])} | +{format_cop(row_sel['sobrecosto_avaluo_cop'])} |
            | **Impuesto** | {format_cop(row_sel['impuesto_liquidado_actual'])} | {format_cop(row_sel['impuesto_esperado_ia'])} | **+{format_cop(row_sel['sobrecosto_impuesto_cop'])}** |
            | **Alza** | +{row_sel['incremento_impuesto_pct']:.1f}% | Límite: 50% | **Vulnera Ley** |
            """
        )

    # BOTÓN DE GENERACIÓN Y DESCARGA DIRECTA
    st.markdown("<br/>", unsafe_allow_html=True)
    pdf_bytes = generate_audit_pdf(row_sel.to_dict())

    dcol1, dcol2 = st.columns([6, 6])
    with dcol1:
        st.download_button(
            label="📥 DESCARGAR DICTAMEN PERICIAL EN PDF (FORMATO OFICIAL)",
            data=pdf_bytes,
            file_name=f"Reclamacion_Predial_Cajica_{row_sel['codigo_predial_npn']}.pdf",
            mime="application/pdf",
            type="primary",
            use_container_width=True
        )

    with dcol2:
        st.caption("El documento contiene 2 páginas estructuradas con formato de petitorio administrativo, cuadro pericial y firmas legales.")
