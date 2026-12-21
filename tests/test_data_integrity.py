"""Pruebas de contrato y validación de datos para Auditor Catastral Inteligente de Cajicá."""
from pathlib import Path
import json
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "dataset_predial_cajica_auditado_ia.parquet"
TARIFAS_PATH = BASE_DIR / "Fuentes" / "Estatuto_Tributario" / "Tarifas_Predial_Cajica.json"
VEREDAS_PATH = BASE_DIR / "Fuentes" / "IGAC_Geoportal" / "Cajica_Veredas.geojson"
LIMITE_PATH = BASE_DIR / "Fuentes" / "IGAC_Geoportal" / "Cajica_Limite_Municipal.geojson"


def test_required_data_artifacts_exist():
    assert DATA_PATH.exists(), "Falta el dataset procesado en parquet"
    assert TARIFAS_PATH.exists(), "Falta el archivo de tarifas del Estatuto Tributario"
    assert VEREDAS_PATH.exists(), "Falta la capa GeoJSON de veredas"
    assert LIMITE_PATH.exists(), "Falta la capa GeoJSON del límite municipal"


def test_dataset_schema_and_volume():
    df = pd.read_parquet(DATA_PATH)
    assert len(df) > 20000, f"Se esperaban >20.000 predios, se encontraron {len(df)}"
    assert len(df.columns) >= 10, "El dataset auditado debe tener al menos 10 columnas"
    assert not df.empty


def test_geojson_and_tarifas_valid_json():
    with TARIFAS_PATH.open("r", encoding="utf-8") as f:
        tarifas = json.load(f)
    assert isinstance(tarifas, (dict, list)) and len(tarifas) > 0

    with VEREDAS_PATH.open("r", encoding="utf-8") as f:
        veredas = json.load(f)
    assert veredas.get("type") == "FeatureCollection"
    assert len(veredas.get("features", [])) > 0
