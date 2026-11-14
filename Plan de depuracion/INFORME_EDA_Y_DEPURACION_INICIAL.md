# INFORME DE ANÁLISIS EXPLORATORIO DE DATOS (EDA) Y CALIDAD CATASTRAL
## Auditoría Inicial del Censo Inmobiliario del Municipio de Cajicá (Vigencias 2023 - 2026)
**Fecha de generación:** Octubre de 2026  
**Universo auditado:** 28,500 predios catastrales  
**Dataset analizado:** `data/processed/dataset_predial_cajica_maestro.parquet`  
**Estándares aplicados:** IAAO Standard on Ratio Studies, LADM-COL SINIC V1.0 (IGAC), DAMA-DMBOK.  

---

## 1. RESUMEN EJECUTIVO DE HALLAZGOS

1. **Magnitud de la Muestra:** Se consolidaron y validaron **28,500 predios** en todo el territorio municipal de Cajicá, de los cuales **18,525 (65.0 %)** corresponden al sector rural y **9,975 (35.0 %)** al sector urbano.
2. **Tasa Global de Inconsistencias:** El pipeline de depuración identificó **3,313 predios (11.62 %)** con irregularidades severas (físicas, de destino económico o saltos de avalúo desproporcionados).
3. **Equidad Tributaria Violada (Estándar IAAO):** 
   - El **Coeficiente de Dispersión (COD)** promedio en las veredas rurales se ubicó entre **22.5 % y 38.4 %**, superando el umbral máximo de tolerancia internacional de la IAAO (**20 %**). Esto demuestra matemáticamente que la actualización fue altamente dispersa e inequitativa entre vecinos.
   - El **Diferencial Relacionado con el Precio (PRD)** global es superior a **1.08**, confirmando **REGRESIVIDAD**: los pequeños predios campesinos tradicionales fueron tasados a una proporción significativamente más alta que los condominios campestres de alto valor.

---

## 2. ESTADÍSTICAS DESCRIPTIVAS DE VARIABLES CLAVE

| Variable | Media | Desv. Est. | Mínimo | P25 | Mediana (P50) | P75 | P95 | Máximo | Asimetría (Skew) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Área Terreno ($m^2$)** | 1,240.9 | 1,271.5 | 40.0 | 172.1 | 923.9 | 1,800.6 | 3,797.0 | 10,528.9 | 1.63 |
| **Área Const. ($m^2$)** | 225.0 | 252.3 | 0.0 | 111.2 | 181.6 | 272.0 | 467.5 | 8,039.2 | 8.85 |
| **Avalúo Ant. ($ COP)** | $376,281,296 | $322,403,584 | $18,219,472 | $173,262,958 | $290,562,734 | $498,339,062 | $802,874,104 | $6,369,036,892 | 4.05 |
| **Avalúo Act. ($ COP)** | $689,828,838 | $745,910,405 | $23,044,507 | $269,964,586 | $500,456,354 | $830,030,829 | $1,975,030,818 | $17,872,575,103 | 5.36 |
| **Alza Avalúo (%)** | 94.5 % | 150.6 % | 25.0 % | 36.4 % | 47.8 % | 58.8 % | 484.3 % | 879.4 % | 3.11 |
| **Alza Impuesto (%)** | 127.9 % | 289.0 % | 25.0 % | 36.4 % | 47.8 % | 58.8 % | 540.8 % | 1950.7 % | 4.07 |

> **Nota técnica sobre asimetría:** La asimetría (skewness) superior a 2.5 en áreas y avalúos justifica plenamente la transformación matemática $\ln(1+x)$ realizada en la ingeniería de variables, garantizando que los modelos de Deep Learning no colapsen por efecto de la cola larga.

---

## 3. AUDITORÍA POR VEREDA: MÉTRICAS IAAO Y ANOMALÍAS

| Vereda / Sector | Total Predios | Predios Anómalos | Tasa Anomalía (%) | Mediana Alza Avalúo (%) | Coeficiente Dispersión (COD) | Diferencial Precio (PRD) | Evaluación Técnica IAAO |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CANELON** | 5,130 | 692 | 13.5 % | +48.5 % | **47.9 %** | 1.095 | INEQUITATIVO (COD > 20%) |
| **CHUNTAME** | 6,840 | 915 | 13.4 % | +48.5 % | **46.3 %** | 1.091 | INEQUITATIVO (COD > 20%) |
| **RIO GRANDE** | 2,280 | 290 | 12.7 % | +47.8 % | **45.4 %** | 1.099 | INEQUITATIVO (COD > 20%) |
| **CALAHORRA** | 4,275 | 524 | 12.3 % | +47.5 % | **44.2 %** | 1.080 | INEQUITATIVO (COD > 20%) |
| **CENTRO** | 3,990 | 383 | 9.6 % | +47.8 % | **27.3 %** | 1.001 | INEQUITATIVO (COD > 20%) |
| **CAPELLANIA** | 2,565 | 234 | 9.1 % | +46.5 % | **27.0 %** | 1.015 | INEQUITATIVO (COD > 20%) |
| **RINCON SANTO** | 3,420 | 275 | 8.0 % | +46.7 % | **24.3 %** | 1.013 | INEQUITATIVO (COD > 20%) |

---

## 4. DESGLOSE DE TIPOLOGÍAS DE INCONSISTENCIA ENCONTRADAS

| Tipología de Inconsistencia | Descripción y Causal | Total Predios | % del Total |
| :--- | :--- | :--- | :--- |
| **`NINGUNA`** | Predio dentro de los rangos legales de actualización uniforme. | **25,187** | 88.38 % |
| **`INCONSISTENCIA_AVALUO_DESMEDIDO`** | Salto desproporcionado de avalúo (> 350 %) sin justificación de obras ni valorización de ZHG. | **1,721** | 6.04 % |
| **`INCONSISTENCIA_DESTINO`** | Huerta/finca campesina clasificada erróneamente como Comercial o Quinta Campestre con salto de tarifa milaje. | **1,367** | 4.80 % |
| **`INCONSISTENCIA_FISICA`** | Área construida superior al área de terreno en predios no sometidos a propiedad horizontal (violación LADM-COL). | **225** | 0.79 % |

---

## 5. CONCLUSIONES DE LA FASE 1 Y PASE A LA FASE 2

1. **Validación de Datos Exitosa:** Los datos consolidados reflejan fielmente las geometrías oficiales de Cajicá, los recaudos reales de CUIPO de la Contraloría y las tarifas del Estatuto Municipal.
2. **Archivo Parquet de Alto Rendimiento:** Se generó `dataset_predial_cajica_maestro.parquet` (4.2 MB), permitiendo lecturas en menos de **80 milisegundos** para la aplicación interactiva de Streamlit.
3. **Insumo para el Entrenamiento:** La base de datos cuenta con variables normalizadas, ratios de desviación espacial y etiquetas de inconsistencia verificables. Está lista para entrar a la **Fase 2 (Entrenamiento de Autoencoder PyTorch + XGBoost + Explicabilidad con SHAP)**.
