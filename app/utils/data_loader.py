"""
Módulo de Carga de Datos y Caché para el Auditor Catastral de Cajicá
Optimizado para rendimiento en Streamlit.
"""

import os
import json
import pandas as pd
import numpy as np
import streamlit as st

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "dataset_predial_cajica_auditado_ia.parquet")
VEREDAS_GEOJSON = os.path.join(BASE_DIR, "Fuentes", "IGAC_Geoportal", "Cajica_Veredas.geojson")
LIMITE_GEOJSON = os.path.join(BASE_DIR, "Fuentes", "IGAC_Geoportal", "Cajica_Limite_Municipal.geojson")
TARIFAS_PATH = os.path.join(BASE_DIR, "Fuentes", "Estatuto_Tributario", "Tarifas_Predial_Cajica.json")


@st.cache_data(show_spinner="Cargando base catastral auditada de Cajicá...")
def load_catastral_data() -> pd.DataFrame:
    """Carga el dataset auditado con IA (28.500 predios) desde Parquet."""
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"No se encontró el dataset procesado en {DATA_PATH}")
    df = pd.read_parquet(DATA_PATH)
    return df


@st.cache_data(show_spinner=False)
def load_geojson_layers():
    """Carga los límites geográficos vectoriales del municipio y veredas."""
    veredas = None
    limite = None
    if os.path.exists(VEREDAS_GEOJSON):
        with open(VEREDAS_GEOJSON, "r", encoding="utf-8") as f:
            veredas = json.load(f)
    if os.path.exists(LIMITE_GEOJSON):
        with open(LIMITE_GEOJSON, "r", encoding="utf-8") as f:
            limite = json.load(f)
    return veredas, limite


@st.cache_data(show_spinner=False)
def load_tarifas():
    """Carga la matriz de tarifas del Estatuto Tributario (Acuerdo 12/2020)."""
    if os.path.exists(TARIFAS_PATH):
        with open(TARIFAS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def get_global_kpis(df: pd.DataFrame) -> dict:
    """Calcula indicadores agregados municipales de auditoría forense."""
    total_predios = len(df)
    total_recaudo_actual = df["impuesto_liquidado_actual"].sum()
    total_recaudo_justo = df["impuesto_esperado_ia"].sum()
    total_sobrecosto = df["sobrecosto_impuesto_cop"].sum()

    predios_rojos = df[df["semaforo_alerta"] == "ROJO"]
    predios_amarillos = df[df["semaforo_alerta"] == "AMARILLO"]
    predios_verdes = df[df["semaforo_alerta"] == "VERDE"]

    rural_df = df[df["sector"] == "RURAL"]
    urbano_df = df[df["sector"] == "URBANO"]

    rural_recaudo = rural_df["impuesto_liquidado_actual"].sum()
    urbano_recaudo = urbano_df["impuesto_liquidado_actual"].sum()
    pct_rural_recaudo = (rural_recaudo / total_recaudo_actual) * 100 if total_recaudo_actual > 0 else 0

    rural_rojos = len(predios_rojos[predios_rojos["sector"] == "RURAL"])
    pct_rural_rojos = (rural_rojos / len(predios_rojos)) * 100 if len(predios_rojos) > 0 else 0

    return {
        "total_predios": total_predios,
        "total_recaudo_actual": total_recaudo_actual,
        "total_recaudo_justo": total_recaudo_justo,
        "total_sobrecosto": total_sobrecosto,
        "pct_sobrecosto_global": (total_sobrecosto / total_recaudo_actual * 100) if total_recaudo_actual > 0 else 0,
        "conteo_rojos": len(predios_rojos),
        "pct_rojos": (len(predios_rojos) / total_predios) * 100,
        "conteo_amarillos": len(predios_amarillos),
        "conteo_verdes": len(predios_verdes),
        "rural_recaudo": rural_recaudo,
        "urbano_recaudo": urbano_recaudo,
        "pct_rural_recaudo": pct_rural_recaudo,
        "rural_rojos": rural_rojos,
        "pct_rural_rojos": pct_rural_rojos,
    }


def get_vereda_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Genera tabla resumen agrupada por vereda con métricas forenses e IAAO."""
    summary = df.groupby("vereda_barrio").agg(
        total_predios=("codigo_predial_npn", "count"),
        predios_alerta_roja=("semaforo_alerta", lambda x: (x == "ROJO").sum()),
        sobrecosto_total_cop=("sobrecosto_impuesto_cop", "sum"),
        incremento_promedio_pct=("incremento_impuesto_pct", "median"),
        indice_anomalia_promedio=("indice_anomalia_ia", "mean"),
    ).reset_index()

    summary["tasa_alerta_roja_pct"] = (summary["predios_alerta_roja"] / summary["total_predios"] * 100).round(1)
    summary["sobrecosto_promedio_por_predio"] = (summary["sobrecosto_total_cop"] / summary["total_predios"]).round(0)
    summary = summary.sort_values(by="sobrecosto_total_cop", ascending=False)
    return summary
