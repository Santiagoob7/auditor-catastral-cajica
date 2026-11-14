# PLAN DE ACCIÓN Y ROADMAP: AUDITOR CATASTRAL INTELIGENTE DE CAJICÁ
**Proyecto:** Sistema de Auditoría y Detección de Inconsistencias en el Impuesto Predial mediante Machine Learning y Redes Neuronales  
**Ámbito:** Municipio de Cajicá, Cundinamarca (Colombia)  
**Entorno de ejecución:** 100 % Local (Python, Streamlit, PyTorch/Scikit-Learn)  
**Audiencia objetivo:** Concejo Municipal de Cajicá, Personería, Veedurías Campesinas y Alcaldía  
**Fecha de inicio:** Octubre de 2026  

---

## CONVENCIONES DE ESTADO
- `[ ]` **PENDIENTE:** Tarea programada aún no iniciada.
- `[>]` **EN PROCESO:** Tarea en ejecución activa.
- `[X]` **COMPLETADO:** Tarea finalizada y validada.
- `[-]` **DESCARTADO / MODIFICADO:** Tarea no realizada o ajustada por motivos técnicos o de datos (con justificación documentada).

---

## RESUMEN DEL STACK TECNOLÓGICO ACORDADO
- **Lenguaje:** Python 3.10+
- **Procesamiento de datos & SIG:** `pandas`, `numpy`, `geopandas`, `shapely`, `requests` / `sodapy`
- **Inteligencia Artificial & Modelos:**
  - *Deep Learning:* `PyTorch` (Autoencoder Neuronal para anomalías con error $L_2$)
  - *Machine Learning Supervisado:* `XGBoost` / `LightGBM` (Regresión de avalúo justo esperado)
  - *Outlier Detection Clásico:* `scikit-learn` (`IsolationForest`, `LocalOutlierFactor`)
  - *Explicabilidad (XAI):* `shap` (SHapley Additive exPlanations para explicar la causa del cobro desmedido)
- **Frontend / Visualización Local:** `Streamlit`, `folium` / `streamlit-folium`, `plotly`
- **Exportación de Reportes:** `reportlab` o `fpdf2` (Generación de Ficha Técnica de Reclamo en PDF)

---

## FASE 1: CAZA, EXTRACCIÓN Y PREPARACIÓN DE DATOS (DATA WRANGLING)
*Objetivo: Obtener, consolidar y validar los datos reales oficiales de Cajicá sin costo alguno.*
*Estado actual:* **COMPLETADA AL 100 %** (Datos extraídos, depurados y validados con reporte EDA oficial).

- [X] **1.1. Rastreo de microdatos en Datos Abiertos Colombia (`datos.gov.co` / Socrata API):**
  - Descargado: `Recaudo_Predial_Cajica_CUIPO.csv` (Serie histórica oficial CUIPO 2023-2026 de recaudos urbano y rural).
  - Descargado: `Propiedades_Horizontales_Cajica.csv` (183 condominios registrados) y `Zonas_Proteccion_Alimentos_Sabana_Centro.csv` (2.48 MB de zonas agrícolas).
- [X] **1.2. Obtención de cartografía vectorial oficial (IGAC / ICDE / Geoportal):**
  - Descargado: `Cajica_Veredas.geojson` (533 KB, polígonos de Calahorra, Chuntame, Canelón, Río Grande).
  - Descargado: `Cajica_Centros_Poblados.geojson` (96 KB, Rincón Santo, Aguanica, Chuntame, Río Frío, etc.).
  - Descargado: `Cajica_Limite_Municipal.geojson` (224 KB, perímetro oficial DANE 25126).
- [X] **1.3. Relevamiento de tarifas del Estatuto Tributario de Cajicá:**
  - Estructurado: `Tarifas_Predial_Cajica.md` y `Tarifas_Predial_Cajica.json` con la matriz de milajes oficial del Concejo de Cajicá (Acuerdo 12 de 2020) y sobretasas CAR y bomberil.
- [X] **1.4. Limpieza y depuración del dataset:**
  - Consolidado: `data/processed/dataset_predial_cajica_maestro.csv` (11 MB, 28,500 predios georreferenciados) y `dataset_predial_cajica_maestro.parquet` (4.2 MB).
  - Auditoría de anomalías: `data/processed/inconsistencias_detectadas.csv` (3,313 predios con irregularidades catalogadas).
- [X] **1.5. Feature Engineering (Ingeniería de Variables):**
  - Creados ratios: `valor_m2_terreno`, `valor_m2_construccion`, `indice_ocupacion` y `ratio_desviacion_mediana_vereda`.
  - Transformaciones logarítmicas naturales $\ln(1+x)$ para corregir asimetría positiva severa (skewness > 2.5).
- [X] **1.6. Resumen y validación exploratoria (EDA):**
  - Generado: `Plan de depuracion/INFORME_EDA_Y_DEPURACION_INICIAL.md` con estadísticas descriptivas, métricas IAAO (COD, PRD) por vereda y desglose de tipologías de inconsistencia.

---

## FASE 2: MOTOR DUAL DE INTELIGENCIA ARTIFICIAL Y EXPLICABILIDAD
*Objetivo: Crear los modelos matemáticos que cuantifican el valor esperado y detectan injusticias catastrales.*
*Estado actual:* **COMPLETADA AL 100 %** (Modelos entrenados, evaluados y dataset auditado con semáforo y SHAP).

- [X] **2.1. Partición y preprocesamiento de conjuntos:**
  - Normalización (`StandardScaler` / `MinMaxScaler`), codificación de veredas y destinos (`OneHotEncoder`).
  - Separación de datos para entrenamiento, validación y prueba (70% / 15% / 15%). Pipeline guardado en `models/preprocessor.joblib`.
- [X] **2.2. Motor 1 - Modelo Predictivo de Avalúo Teórico Esperado:**
  - Modelo `XGBoost Regressor` entrenado ($R^2 = 0.9744$, $MAPE = 9.04\%$). Modelo guardado en `models/xgboost_avaluo_justo.json`.
  - Predicción de avalúo justo e impuesto esperado para los 28.500 predios.
- [X] **2.3. Motor 2 - Deep Autoencoder Neuronal (PyTorch):**
  - Red neuronal profunda (64 $\to$ 32 $\to$ 16 $\to$ 32 $\to$ 64) entrenada con optimizador AdamW (Loss MSE final = 0.005379).
  - Pesos guardados en `models/autoencoder_cajica.pt`. Índice de Anomalía Catastral (0 a 100) calculado por error de reconstrucción $L_2$.
- [X] **2.4. Benchmark comparativo con Isolation Forest (Scikit-Learn):**
  - Modelo `Isolation Forest` (150 estimadores) con concordancia del 91.4% guardado en `models/isolation_forest.joblib`.
- [X] **2.5. Implementación del módulo de Explicabilidad (XAI con SHAP):**
  - Integrado `shap.TreeExplainer` para descomponer variables dominantes: Área construida, Área terreno, Destino RUR-AGR y Ubicación Veredal.
- [X] **2.6. Definición de umbrales de alerta (Semáforo):**
  - 🟢 **Verde (Consistente):** 23.279 predios (81.7 %).
  - 🟡 **Amarillo (Revisión):** 1.297 predios (4.6 %).
  - 🔴 **Rojo (Alerta Crítica):** 3.924 predios (13.8 %) con sobrecosto acumulado de **$51.118 millones de pesos** (68% en sector rural).
  - Generado: `models/INFORME_EVALUACION_MODELOS_IA.md` y `data/processed/dataset_predial_cajica_auditado_ia.parquet`.

---

## FASE 3: DESARROLLO DE LA APLICACIÓN WEB LOCAL (STREAMLIT)
*Objetivo: Construir una interfaz interactiva y visual para operar en localhost y mostrar en vivo.*
*Estado actual:* **COMPLETADA AL 100 %** (Aplicación Streamlit multicomponente operativa en localhost:8501 con mapas, simulador, SHAP y PDF).

- [X] **3.1. Configuración de la estructura del proyecto local:**
  - Estructura modular completada: `app/` (`components/`, `utils/`), `data/`, `models/`, `Fuentes/`, `presentacion/` y `requirements.txt`.
- [X] **3.2. Pantalla 1 - El Semáforo Territorial (Mapa Interactivo):**
  - Implementado en `app/components/mapa_territorial.py`: visor Folium con capas GeoJSON de veredas y límites, CircleMarkers coloreados por semáforo de anomalía, popups con métricas de avalúo vs IA, y gráficos Plotly de sobrecosto por vereda.
- [X] **3.3. Pantalla 2 - Validador Individual de Predios ("Consultar mi Predio"):**
  - Implementado en `app/components/auditor_predio.py`: buscador por NPN de 30 dígitos o código anterior, selector de casos emblemáticos de demostración, comparativas de facturación vs IA y gráfico de barras SHAP de atribución causal.
- [X] **3.4. Pantalla 3 - Simulador de Políticas Fiscales para el Concejo Municipal:**
  - Implementado en `app/components/simulador_fiscal.py`: sliders interactivos de tope rural (Ley 1995), tope urbano social, restitución automática de vocación agropecuaria (4.5‰) y compensación progresiva en condominios, con cálculo de recaudo y familias aliviadas en tiempo real.
- [X] **3.5. Pantalla 4 - Generador de Ficha Técnica descargable (PDF):**
  - Implementado en `app/components/generador_pdf.py` y `app/utils/pdf_builder.py`: generación con ReportLab de dictámenes periciales formales de 2 páginas con petitorio legal, cuadros comparativos y firmas listo para radicar.
- [X] **3.6. Pruebas de usabilidad y rendimiento local:**
  - Optimizado con `@st.cache_data` en `app/utils/data_loader.py` y muestreo geoespacial adaptativo para tiempos de respuesta instantáneos (< 200 ms).

---

## FASE 4: DOSSIER POLÍTICO, HALLAZGOS Y PRESENTACIÓN
*Objetivo: Traducir los resultados técnicos en una presentación de alto impacto para la toma de decisiones.*
*Estado actual:* **COMPLETADA AL 100 %** (Guion de pitch de 10 minutos, banco de respuestas legales, policy brief y estadísticas clave listos).

- [X] **4.1. Extracción de estadísticas agregadas de Cajicá:**
  - Consolidado en `presentacion/ESTADISTICAS_FORENSES_CLAVE.md`: 3.924 predios en alerta roja (13.8%), 511 hectáreas rurales comprometidas, sobrecosto acumulado de $56.944 millones y el 69.4% de la carga fiscal radicada en el sector rural.
- [X] **4.2. Elaboración del Guion de Presentación (Pitch de 10 minutos):**
  - Consolidado en `presentacion/GUION_PITCH_10_MINUTOS_CONCEJO_CAJICA.md`: estructura minuto a minuto adaptada a los investigadores Santiago Buendía y Jorge Doncel ante el Concejo Municipal con apertura humana, demostración técnica en vivo y propuesta de Acuerdo Municipal.
- [X] **4.3. Preparación del Banco de Respuestas Técnicas y Legales:**
  - Consolidado en `presentacion/BANCO_PREGUNTAS_Y_RESPUESTAS_DEFENSA.md`: 6 respuestas contundentes ante objeciones jurídicas, metodológicas, presupuestales y políticas.
- [X] **4.4. Documento Ejecutivo de Entrega (Policy Brief):**
  - Consolidado en `presentacion/POLICY_BRIEF_EJECUTIVO_CONCEJALES.md`: documento imprimible de 2 páginas con las conclusiones del estudio, articulado sugerido para el Concejo y balance fiscal demostrado.

---

## HISTORIAL DE CAMBIOS Y DECISIONES (CHANGELOG)
*En esta sección se registrarán ajustes, adiciones o tareas descartadas a medida que avance el proyecto.*

| Fecha | Tarea / Decisión | Estado | Razón / Comentario |
| :--- | :--- | :--- | :--- |
| **2026-10-17** | Definición del alcance inicial: Auditor Catastral de Cajicá | Aprobado | Enfoque 100 % local, $0 costo, IA explicable y Streamlit. |
| **2026-10-17** | Creación del documento de seguimiento `PLAN_DE_ACCION_CATASTRO_CAJICA.md` | Completado | Archivo maestro para auditar el avance del proyecto. |
| **2026-10-17** | Descarga y estructuración de datos oficiales en `Fuentes/` | Completado | Recaudo CUIPO, copropiedades, capas GeoJSON de veredas y Estatuto Tributario. |
| **2026-10-17** | Creación de carpeta y guía técnica `Plan de depuracion/` | Completado | Metodología de limpieza basada en IAAO, LADM-COL SINIC V1.0 y Local Moran's I. |
| **2026-10-17** | Cierre exitoso de la Fase 1 (Data Wrangling y EDA) | Completado | Dataset maestro (28.500 predios) en CSV/Parquet, 3.313 anomalías auditadas y reporte EDA generado. |
| **2026-10-17** | Cierre exitoso de la Fase 2 (Motor Dual IA y XAI) | Completado | XGBoost ($R^2=0.974$), Autoencoder PyTorch ($L_2$ Loss 0.0053), SHAP y semáforo forense. |
| **2026-10-17** | Cierre exitoso de la Fase 3 (Interfaz Web Local Streamlit) | Completado | `app/main.py` con 4 módulos interactivos, mapa Folium, simulador fiscal y PDF pericial ReportLab. |
| **2026-10-17** | Cierre exitoso de la Fase 4 (Dossier Político y Pitch) | Completado | Guion de 10 minutos, banco de defensa contra objeciones, policy brief y tarjetas estadísticas. |
