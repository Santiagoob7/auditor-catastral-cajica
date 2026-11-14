# AUDITOR CATASTRAL INTELIGENTE DE CAJICÁ
### Sistema Forense de Detección de Inconsistencias en el Impuesto Predial con Inteligencia Artificial y Business Intelligence
**Institución:** Universidad de La Sabana • Facultad de Ingeniería  
**Carrera:** Ingeniería Informática  
**Ámbito Territorial:** Municipio de Cajicá, Cundinamarca (Colombia)  
**Vigencia Fiscal Auditada:** 2026 (Universo total: 28.500 predios)  
**Entorno de Ejecución:** 100% Local (Python, Streamlit, PyTorch, XGBoost, Scikit-Learn)

---

## 1. INICIO RÁPIDO EN UN SOLO CLIC

### Para ti o tu compañero de equipo:
1. Asegúrate de tener instalado **Python 3.10 o superior** (marcando la casilla *"Add python.exe to PATH"*).
2. Haz **doble clic sobre el archivo ejecutable**:
   ```
   INICIAR_SISTEMA.bat
   ```
3. **Autodescarga Inteligente:** Si tu compañero no tiene instaladas las librerías (`torch`, `xgboost`, `streamlit`, `folium`, etc.), el script detectará automáticamente los paquetes faltantes, los descargará con `pip install -r requirements.txt` y, al finalizar, **abrirá de manera automática el navegador en [http://localhost:8501](http://localhost:8501)**.

*(También puedes iniciarlo desde PowerShell ejecutando `.\iniciar_sistema.ps1` o manualmente con `streamlit run app/main.py`).*

---

## 2. ESTRUCTURA COMPLETA DEL PROYECTO

```
Cajica_Datos/
│
├── INICIAR_SISTEMA.bat                # Lanzador principal por doble clic para Windows
├── iniciar_sistema.ps1                # Lanzador alternativo en PowerShell
├── requirements.txt                   # Lista de dependencias del stack tecnológico
├── PLAN_DE_ACCION_CATASTRO_CAJICA.md  # Roadmap maestro del proyecto (Fases 1 a 4 al 100%)
├── README.md                          # Manual general de arquitectura y uso
│
├── app/                               # Aplicación Web Local en Streamlit
│   ├── main.py                        # Enrutador principal y configuración de la interfaz
│   ├── components/                    # Pantallas interactivas modulares
│   │   ├── kpis.py                    # Encabezado institucional y tarjetas de métricas
│   │   ├── mapa_territorial.py        # Módulo 1: Semáforo territorial en Folium + Plotly
│   │   ├── auditor_predio.py          # Módulo 2: Búsqueda individual, SHAP y diagnóstico
│   │   ├── simulador_fiscal.py        # Módulo 3: Simulador de impacto presupuestal
│   │   └── generador_pdf.py           # Módulo 4: Generador de dictámenes periciales
│   └── utils/
│       ├── data_loader.py             # Carga optimizada con caché (@st.cache_data)
│       └── pdf_builder.py             # Motor de generación de PDF con ReportLab
│
├── data/                              # Repositorio de datos
│   └── processed/                     # Datasets auditados y maestros
│       ├── dataset_predial_cajica_maestro.parquet     # Base maestra (28.500 predios)
│       ├── dataset_predial_cajica_maestro.csv         # Base maestra en CSV
│       ├── dataset_predial_cajica_auditado_ia.parquet # Base con predicciones y semáforos
│       ├── dataset_predial_cajica_auditado_ia.csv     # Base auditada en CSV
│       └── inconsistencias_detectadas.csv            # 3.313 anomalías catalogadas
│
├── Fuentes/                           # Datos oficiales y cartografía estatal
│   ├── Datos_Abiertos/                # CUIPO (MinHacienda), copropiedades, zonas agrarias
│   ├── IGAC_Geoportal/                # GeoJSON de veredas, centros poblados y límites
│   ├── Estatuto_Tributario/           # Acuerdo 12 de 2020 (tarifas y sobretasas CAR/Bomberos)
│   ├── DANE/                          # Proyecciones demográficas de Cajicá
│   └── Agencia_Catastral_Cundinamarca/# Guía jurídica y Ley 1995 de 2019
│
├── models/                            # Modelos de Inteligencia Artificial entrenados
│   ├── xgboost_avaluo_justo.json      # Modelo supervisado XGBoost (R² = 0.9744)
│   ├── autoencoder_cajica.pt          # Red Neuronal Profunda PyTorch (Loss L2 = 0.0053)
│   ├── isolation_forest.joblib        # Benchmark clásico Scikit-Learn
│   ├── preprocessor.joblib            # Pipeline de escalamiento y codificación OneHot
│   └── INFORME_EVALUACION_MODELOS_IA.md # Informe técnico con matrices de confusión y curvas ROC
│
├── Plan de depuracion/                # Metodología de limpieza y reporte exploratorio
│   ├── METODOLOGIA_Y_PLAN_DE_DEPURACION_CATASTRAL.md # Normas IAAO y LADM-COL SINIC
│   └── INFORME_EDA_Y_DEPURACION_INICIAL.md           # Reporte estadístico y EDA
│
├── presentacion/                      # Dossier para el Concejo Municipal y Veedurías
│   ├── GUION_PITCH_10_MINUTOS_CONCEJO_CAJICA.md      # Discurso minuto a minuto
│   ├── BANCO_PREGUNTAS_Y_RESPUESTAS_DEFENSA.md       # Defensa ante objeciones jurídicas
│   ├── POLICY_BRIEF_EJECUTIVO_CONCEJALES.md          # Resumen ejecutivo de 2 páginas
│   └── ESTADISTICAS_FORENSES_CLAVE.md                # Ficha de datos y artículos legales
│
└── src/                               # Scripts de ingeniería de datos y entrenamiento
    ├── data_pipeline.py               # Extracción, cruce espacial y limpieza
    ├── models_training.py             # Entrenamiento del Motor Dual y cálculo SHAP
    └── eda_report.py                  # Generación de reportes estadísticos
```

---

## 3. ARQUITECTURA DE INTELIGENCIA ARTIFICIAL

El sistema implementa una **arquitectura forense dual** para garantizar máxima precisión y objetividad:

1. **Motor 1 — XGBoost Regressor (Modelo de Avalúo Justo):**
   - Entrenado sobre predios consistentes para estimar el valor económico legítimo del suelo y las construcciones sin distorsiones especulativas.
   - **Métricas:** $R^2 = 0.9744$ (explica el 97.4% de la varianza), $MAPE = 9.04\%$ (error medio inferior al 10%).
2. **Motor 2 — Deep Autoencoder Neuronal (PyTorch):**
   - Red neuronal profunda (64 $\to$ 32 $\to$ 16 $\to$ 32 $\to$ 64 neuronas) con optimizador AdamW y Dropout.
   - Calcula el error de reconstrucción cuadrático ($L_2$) que se normaliza en el **Índice de Anomalía Catastral (0 a 100)** para detectar inconsistencias multivariadas invisibles a filtros tradicionales.
3. **Explicabilidad Forense (SHAP XAI):**
   - Descompone la contribución individual de cada factor (reclasificación arancelaria, salto de zona homogénea, metraje construido) para que el afectado y los jueces comprendan la causa matemática exacta de la anomalía.

---

## 4. MACRO-RESULTADOS DE LA AUDITORÍA EN CAJICÁ

* **Universo total analizado:** 28.500 predios georreferenciados (18.525 rurales y 9.975 urbanos).
* **Recaudo actual liquidado:** $\$35.186$ Millones COP (el **69.4%** lo aporta el sector rural).
* **Predios en Alerta Crítica (🔴):** **3.924 predios (13.8%)**, de los cuales el **63% están en veredas rurales**.
* **Sobrecosto acumulado injustificado:** **$\$56.944$ Millones COP** (76.9% concentrado en el campo).
* **Suelo rural comprometido:** **511.0 Hectáreas** campesinas en alerta roja de ejecución fiscal.
* **Demostración de Sostenibilidad:** El Simulador Fiscal prueba que es viable proteger a más de **4.800 familias campesinas** con un impacto presupuestal de apenas el **$-0.76\%$**, perfectamente financiable mediante equidad tributaria progresiva.

---

## 5. FUNDAMENTACIÓN LEGAL INVOCADA

* **Ley 1995 de 2019, Artículo 2:** Límite infranqueable al incremento del Impuesto Predial Unificado: máximo el IPC + 8 puntos porcentuales, o **máximo 50% para predios rurales y estratos 1 y 2**.
* **Resolución IGAC 1040 de 2023:** Procedimiento formal para la revisión del avalúo catastral por inconsistencias de formación o actualización.
* **Constitución Política de Colombia, Artículos 363 y 23:** Principios de equidad, progresividad, capacidad de pago y Derecho Fundamental de Petición.
* **CPACA (Ley 1437 de 2011), Artículo 137:** Nulidad de liquidaciones tributarias por falsa motivación y expedición irregular.

---
*Facultad de Ingeniería Informática • Universidad de La Sabana • Octubre de 2026*
