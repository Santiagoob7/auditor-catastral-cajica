# Auditor Catastral Inteligente de Cajicá

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?logo=streamlit&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-Regressor-189AB4)
![PyTorch](https://img.shields.io/badge/PyTorch-Autoencoder-EE4C2C?logo=pytorch&logoColor=white)
![SHAP](https://img.shields.io/badge/XAI-SHAP-6A1B9A)
![GeoPandas](https://img.shields.io/badge/SIG-GeoPandas%20%7C%20Folium-2E7D32)
![pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)

Plataforma analítica y de auditoría forense para detectar inconsistencias y sobrecostos en el impuesto predial de **Cajicá, Cundinamarca (vigencia 2026)** sobre un universo de **28.500 predios georreferenciados**.

> **Autores:** David Santiago Buendía Londoño ([@Santiagoob7](https://github.com/Santiagoob7)) y Jorge Doncel ([@gevengood](https://github.com/gevengood))

---

## El problema y la solución

- **Problema:** Los procesos de actualización catastral pueden generar incrementos desproporcionados en el avalúo y el impuesto predial (especialmente en zonas rurales), difíciles de detectar y sustentar técnicamente para ciudadanos y autoridades locales.
- **Solución:** Una aplicación web modular que combina **estadística geoespacial**, **IA explicable (SHAP)** y un **motor dual de aprendizaje automático** para:
  1. Visualizar un semáforo territorial de riesgo en mapas interactivos (Folium + Plotly).
  2. Auditar predios individuales explicando matemáticamente qué variables dispararon la anomalía.
  3. Simular escenarios de equidad tributaria y sostenibilidad fiscal.
  4. Generar dictámenes periciales en PDF listos para revisión jurídica (ReportLab / fpdf2).

## Macro-resultados clave

| Indicador | Valor |
| :--- | :--- |
| Universo auditado | **28.500 predios** (18.525 rurales / 9.975 urbanos) |
| Modelo supervisado (XGBoost) | **R² = 0.9744** · **MAPE = 9.04%** |
| Red neuronal profunda (Autoencoder PyTorch) | Loss **L2 = 0.0053** · Índice de Anomalía `0–100` |
| Predios en alerta crítica | **3.924** (`13.8%` del total) |
| Sobrecosto estimado acumulado | **COP 56.944 millones** |

## Arquitectura

```mermaid
flowchart LR
    A["Fuentes oficiales<br/>(IGAC, CUIPO, DANE, Acuerdo 12/2020)"] --> B["Pipeline ETL & SIG<br/>(src/data_pipeline.py)"]
    B --> C[("Dataset Maestro<br/>Parquet / CSV")]
    C --> D["Motor Dual IA<br/>XGBoost + Autoencoder PyTorch"]
    D --> E["Explicabilidad<br/>SHAP XAI"]
    E --> F["Dataset Auditado<br/>(28.500 predios)"]
    F --> G["App Web Streamlit<br/>(Mapa, Auditor, Simulador, PDF)"]
```

## Estructura del proyecto

```text
auditor-catastral-cajica/
├── app/
│   ├── main.py                      # Enrutador principal de Streamlit
│   ├── components/                  # Módulos: KPIs, mapa, auditor SHAP, simulador, PDF
│   └── utils/                       # data_loader.py y pdf_builder.py
├── data/processed/                  # Datasets maestro y auditado (Parquet / CSV)
├── Fuentes/                         # Cartografía IGAC, CUIPO, DANE y Estatuto Tributario
├── models/                          # Modelos entrenados + informe técnico de evaluación
├── src/                             # Pipeline de datos, entrenamiento y EDA
├── tests/                           # Pruebas automatizadas con pytest
├── requirements.txt                 # Dependencias ligeras para despliegue (Streamlit Cloud)
├── requirements-train.txt           # Dependencias completas para reentrenamiento IA
└── .env.example                     # Variables opcionales de entorno
```

## Instalación y ejecución

```bash
# 1. Clonar el repositorio
git clone https://github.com/Santiagoob7/auditor-catastral-cajica.git
cd auditor-catastral-cajica

# 2. Crear entorno virtual e instalar dependencias
python -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate
pip install -r requirements.txt

# (Opcional) Si deseas reentrenar los modelos o correr pytest:
pip install -r requirements-train.txt

# 3. Ejecutar la aplicación
streamlit run app/main.py
```

### Pruebas automatizadas

```bash
pytest -q
```

## Demostración visual

> **Espacio para capturas / GIF:**
> - `docs/images/mapa-territorial.png` — Semáforo territorial por veredas (Folium + Plotly)
> - `docs/images/auditor-shap.png` — Diagnóstico individual y explicación SHAP
> - `docs/images/demo-walkthrough.gif` — Recorrido rápido del simulador fiscal y exportación PDF
