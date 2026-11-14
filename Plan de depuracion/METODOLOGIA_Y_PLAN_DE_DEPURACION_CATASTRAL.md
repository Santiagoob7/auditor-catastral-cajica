# METODOLOGÍA Y PLAN MAESTRO DE DEPURACIÓN DE DATOS CATASTRALES
## Guía Técnica de Limpieza, Validación Topológica y Curaduría Estadística para la Auditoría del Impuesto Predial en Cajicá
**Proyecto:** Auditor Catastral Inteligente de Cajicá  
**Ubicación:** `Plan de depuracion/METODOLOGIA_Y_PLAN_DE_DEPURACION_CATASTRAL.md`  
**Estándares de Referencia:** IAAO (International Association of Assessing Officers), LADM-COL SINIC V1.0 (IGAC / SNR), DAMA-DMBOK y Econometría Espacial (Anselin Local Moran's I).  

---

## 0. INTRODUCCIÓN: EL PRINCIPIO FUNDAMENTAL
En la ciencia de datos aplicada a la gestión pública rige el axioma **"Garbage In, Garbage Out"**: *si entrenas un modelo de Inteligencia Artificial o alimentas un tablero de Business Intelligence con datos sucios, duplicados o mal estructurados, los resultados generarán injusticias tributarias, distorsión fiscal y pérdida de credibilidad política*.

La depuración de datos catastrales **no es simplemente rellenar celdas vacías o eliminar filas con nulos**. Es un proceso de auditoría forense que combina:
1. **Consistencia Jurídica y Normativa:** Cumplimiento de las reglas del modelo oficial colombiano (LADM-COL / IGAC).
2. **Equidad Económica y Estadística:** Adopción de los estándares internacionales de valuación masiva (IAAO).
3. **Coherencia Geoespacial:** Verificación de que los metros cuadrados y los polígonos correspondan a la realidad física del territorio de Cajicá.

```mermaid
flowchart TD
    subgraph Entrada ["1. Ingesta de Datos Crudos"]
        E1["Microdatos Catastrales Alfanuméricos"]
        E2["Capas GeoJSON / Shapefiles de Veredas"]
        E3["Tablas de Recaudo CUIPO y Tarifas Concejo"]
    end

    subgraph Filtro1 ["2. Validación Estructural & LADM-COL"]
        F1_1["Sintaxis del NPN (30 Dígitos)"]
        F1_2["Unicidad de Claves Prediales"]
        F1_3["Integridad Referencial (Terreno vs Construcción)"]
    end

    subgraph Filtro2 ["3. Limpieza Estadística & Atípicos (IAAO)"]
        F2_1["Detección de Ceros e Imposibles Físicos"]
        F2_2["Trimming vs Winsorization de Precios por m²"]
        F2_3["Transformación Logarítmica para Asimetría Positiva"]
    end

    subgraph Filtro3 ["4. Detección de Outliers Espaciales"]
        F3_1["Matriz de Pesos Espaciales (k-NN)"]
        F3_2["Anselin Local Moran's I: Foco en High-Low (HL)"]
        F3_3["Validación de Rondas Hídricas y Suelo Rural Protegido"]
    end

    subgraph Salida ["5. Dataset Maestro Curado"]
        S1["Matriz Limpia para Entrenamiento de Modelos (PyTorch / XGBoost)"]
        S2["Registro de Inconsistencias Flagrantes (Prueba para Reclamaciones)"]
    end

    Entrada --> Filtro1
    Filtro1 --> Filtro2
    Filtro2 --> Filtro3
    F3_1 --> F3_2
    Filtro3 --> Salida
```

---

## 1. FRAMEWORK DE CALIDAD DAMA-DMBOK APLICADO AL CATASTRO DE CAJICÁ

Evaluaremos la calidad del censo inmobiliario bajo las **6 Dimensiones Críticas de Calidad de Datos**:

| Dimensión | Definición en Catastro | Regla de Validación Concreta para Cajicá |
| :--- | :--- | :--- |
| **1. Completitud** | Ausencia de valores nulos o campos críticos sin registrar. | Todo predio debe poseer: Cédula/NPN, Código de Vereda, Destino Económico, Área de Terreno ($>0$ en predios no PH) y Avalúo Catastral ($>0$). |
| **2. Unicidad** | Cero registros duplicados para el mismo bien raíz. | No pueden existir dos predios activos con el mismo Número Predial Nacional (NPN) o código catastral anterior. |
| **3. Validez** | Conformidad con sintaxis, tipos de datos y dominios oficiales. | El destino económico debe pertenecer al catálogo oficial del IGAC (Habitacional, Comercial, Industrial, Agropecuario, etc.). El estrato en zona urbana debe estar en el dominio $\{1, 2, 3, 4, 5, 6\}$. |
| **4. Consistencia Lógica** | Coherencia entre variables relacionadas y topología. | En predios unifamiliares: $\text{Área Construida} \le \text{Área de Terreno}$. Un predio en vereda rural agropecuaria no puede tener simultáneamente tarifa comercial de alta densidad. |
| **5. Exactitud** | Correspondencia de los datos con la realidad física y jurídica. | Coincidencia de áreas catastrales frente a títulos de propiedad registrados en la Oficina de Registro de Instrumentos Públicos (ORIP). |
| **6. Actualidad** | Temporalidad y vigencia fiscal de la información. | Distinción clara entre el avalúo pre-actualización (vigencia base) y el avalúo post-actualización (gestor catastral). |

---

## 2. REGLAS DE CONSISTENCIA OFICIALES DE COLOMBIA (LADM-COL / IGAC)
*Fuente: Modelo de Aplicación LADM_COL SINIC V1.0 (Resolución 301 de 2025 del IGAC) y especificaciones técnicas del Catastro Multipropósito.*

### A. Nivel 1: Validación Estructural y Geodésica
* **Sistema de Coordenadas de Referencia (CRS):** La cartografía vectorial debe proyectarse y validarse en el sistema oficial único **Origen Nacional (EPSG: 9377 / CTM12)** o transformarse sin distorsión a **WGS84 (EPSG: 4326)** para visualizadores web interactivos (Folium/Mapbox).
* **Campos Obligatorios del Paquete Territorial:** Todo predio debe relacionar de forma consistente su `SpatialUnit` (geometría del terreno o punto centroidal) con su registro alfanumérico.

### B. Nivel 2: Sintaxis del Número Predial Nacional (NPN)
El NPN consta de **30 dígitos obligatorios** estructurados en bloques fijos:
$$\underbrace{25}_{\text{Depto}}\;\underbrace{126}_{\text{Mpio}}\;\underbrace{00}_{\text{Zona}}\;\underbrace{00}_{\text{Sector}}\;\underbrace{0000}_{\text{Comuna/Correg}}\;\underbrace{0000}_{\text{Barrio/Vereda}}\;\underbrace{0000}_{\text{Manzana/Pol}}\;\underbrace{0000}_{\text{Predio}}\;\underbrace{0}_{\text{Cond}}\;\underbrace{000}_{\text{Piso/Unidad}}$$
* **Regla de Depuración:** Registros con longitudes distintas a 30 caracteres (o 20 en la convención antigua del IGAC) o con caracteres alfabéticos en campos numéricos deben ser aislados en una tabla de *Excepciones de Sintaxis*.

### C. Nivel 3: Consistencia Lógica y Geométrica
1. **Regla de Terreno No Nulo:** Todo predio individual que no esté sometido al régimen de Propiedad Horizontal (PH) vertical debe poseer un polígono de terreno con área física $> 0$.
2. **Regla de Contención de Construcciones:** Los polígonos de las unidades de construcción (`CR_UnidadConstruccion`) deben estar estrictamente contenidos dentro del polígono del terreno (`CR_Terreno`), con una tolerancia topológica máxima de $0.05\text{ metros}$.
3. **Prohibición de Solapes (Overlaps):** Los terrenos de predios colindantes no pueden intersectarse entre sí ($Area(\text{Terreno}_A \cap \text{Terreno}_B) = 0$).

---

## 3. ESTÁNDARES INTERNACIONALES DE VALUACIÓN MASIVA (IAAO)
*Fuente: IAAO Standard on Mass Appraisal of Real Property & Standard on Ratio Studies.*

En la depuración catastral, el objetivo de la IAAO es garantizar dos principios constitucionales: **Equidad Horizontal** (propiedades similares pagan impuestos similares) y **Equidad Vertical** (propiedades de mayor valor pagan proporcionalmente más que las de menor valor).

### A. Ratios de Valuación Masiva ($A/S$ o $A/V$)
Se define el ratio catastral como la relación entre el **Avalúo Catastral ($A$)** y el **Valor Comercial o Teórico Justo ($V$ o $S$ - Sale Price)**:
$$R_i = \frac{A_i}{V_i}$$

### B. Métrica de Equidad Horizontal: Coeficiente de Dispersión (COD)
Mide la dispersión porcentual promedio de los ratios respecto a la mediana del sector:
$$COD = \frac{100}{\tilde{R}} \times \frac{1}{n} \sum_{i=1}^{n} |R_i - \tilde{R}|$$
*donde $\tilde{R}$ es la mediana de los ratios.*
* **Estándar IAAO para predios residenciales unifamiliares:** $COD \le 15.0\ \%$.
* **Estándar IAAO para predios rurales y comerciales:** $COD \le 20.0\ \%$.
* **Aplicación en Cajicá:** Un sector o vereda con $COD > 30\ \%$ evidencia una **actualización catastral descontrolada e inequitativa**, donde a unos vecinos se les cobró poco y a otros se les infló arbitrariamente el avalúo.

### C. Métrica de Equidad Vertical: Diferencial Relacionado con el Precio (PRD)
Evalúa si el proceso catastral fue progresivo o regresivo:
$$PRD = \frac{\bar{R}}{\bar{R}_w} = \frac{\frac{1}{n}\sum R_i}{\frac{\sum A_i}{\sum V_i}}$$
* **Rango aceptable IAAO:** $0.98 \le PRD \le 1.03$.
* **Diagnóstico de Regresividad ($PRD > 1.03$):** *Los predios de menor valor (campesinos tradicionales) fueron tasados a un porcentaje más alto respecto a su valor real que los predios de lujo (condominios campestres).* En Cajicá, el PRD es la prueba matemática clave ante el Concejo Municipal para demostrar que el "predialazo" castigó a los más vulnerables.

### D. Tratamiento de Valores Atípicos: Trimming vs. Winsorization
* **Trimming (Poda):** Elimina el 1 % o 2.5 % de las colas extremas de la distribución. **Riesgo:** Si borramos a ciegas los predios con alzas de más de 1.000 %, borramos justamente la prueba del abuso catastral que queremos auditar.
* **Winsorization (Tratamiento preferido para el proyecto):** En lugar de descartar los predios con avalúos gigantescos, se acotan los valores extremos al percentil 99 ($P_{99}$) exclusivamente para el cálculo de líneas base del modelo, pero **se preservan intactos en la tabla de auditoría** para emitir las alertas rojas ciudadanas.

---

## 4. DETECCIÓN DE ANOMALÍAS ESPACIALES: ANSELIN LOCAL MORAN'S I

En el mercado inmobiliario, el precio por metro cuadrado depende fuertemente de la ubicación (*Ley de Tobler: todo está relacionado con todo, pero cosas cercanas están más relacionadas que cosas lejanas*).

Para detectar errores catastrales, utilizaremos el **Estadístico de Autocorrelación Espacial Local (LISA - Anselin Local Moran's I)**:

$$I_i = \frac{z_i - \bar{z}}{s^2} \sum_{j=1}^{n} w_{ij} (z_j - \bar{z})$$

*donde $z_i$ es el valor del $/m^2$ en el predio $i$, $w_{ij}$ es la matriz de contigüidad espacial o distancia ($k$-vecinos más cercanos), y $s^2$ es la varianza.*

```
                 CUADRANTES DE ESPACIALIDAD (LISA)
   ┌───────────────────────────────┬───────────────────────────────┐
   │ Cuadrante LH (Low-High)       │ Cuadrante HH (High-High)      │
   │ Valor bajo rodeado de valores │ Conglomerado de alto valor.   │
   │ altos. (Predio deteriorado)   │ (Condominio campestre de lujo)│
   ├───────────────────────────────┼───────────────────────────────┤
   │ Cuadrante LL (Low-Low)        │ Cuadrante HL (High-Low)       │
   │ Conglomerado de bajo valor.   │ VALOR ALTO RODEADO DE BAJOS.  │
   │ (Vereda rural tradicional)    │ ¡ALERTA ROJA: ERROR CATASTRAL!│
   └───────────────────────────────┴───────────────────────────────┘
```

### El Cuadrante "High-Low" (HL) en Cajicá: La Firma del Abuso
* **¿Qué significa matemáticamente?** Un predio que presenta un avalúo por metro cuadrado atípicamente elevado ($z_i \gg 0$), pero cuyos vecinos colindantes son parcelas campesinas de bajo valor ($\sum w_{ij} z_j < 0$).
* **Causa real identificada:** Es el predio campesino al que el gestor catastral le cambió la clasificación económica de *Agropecuario* a *Comercial* o *Urbano* sin que existiera ninguna vía comercial ni transformación física en su entorno.

---

## 5. PIPELINE TÉCNICO DE DEPURACIÓN PASO A PASO (DATA WRANGLING)

Este es el procedimiento algorítmico que ejecutaremos en Python previo al entrenamiento de las redes neuronales:

### Paso 1: Diagnóstico de Salud Inicial (Data Profiling)
1. Calcular el porcentaje de valores nulos por columna (`df.isnull().mean() * 100`).
2. Identificar registros con **imposibles físicos**:
   - $\text{Área Terreno} \le 0$
   - $\text{Área Construida} < 0$
   - $\text{Avalúo Catastral} \le 0$
   - $\text{Área Construida} > \text{Área Terreno}$ (en predios unifamiliares / no PH).
3. Aislamiento automático de estos registros en `data/inconsistencias_fisicas.csv`.

### Paso 2: Estandarización y Armonización Categórica
1. **Destino Económico:** Homologar categorías textuales dispersas a un diccionario cerrado:
   - `['HABITACIONAL', 'VIVIENDA', 'RESIDENCIAL']` $\rightarrow$ `RESIDENCIAL`
   - `['AGRÍCOLA', 'PECUARIO', 'AGROPECUARIO', 'RURAL']` $\rightarrow$ `AGROPECUARIO`
   - `['COMERCIAL', 'LOCAL', 'SERVICIOS']` $\rightarrow$ `COMERCIAL`
   - `['CAMPESTRE', 'QUINTA', 'RECREACIONAL']` $\rightarrow$ `CAMPESTRE_SUBURBANO`
2. **Estratos:** Limpiar valores erróneos en suelo rural (e.g. asignar formalmente categoría `RURAL_SIN_ESTRATO` para evitar que un modelo asuma estrato 0 o nulo como valor numérico).

### Paso 3: Feature Engineering Robusto
Creación de variables derivadas que normalizan las dimensiones del predio:
1. **Valor Metro Cuadrado de Terreno:**
   $$V_{m2\_terreno} = \frac{\text{Avalúo Terreno}}{\text{Área Terreno}}$$
2. **Valor Metro Cuadrado Construido:**
   $$V_{m2\_construccion} = \frac{\text{Avalúo Construcción}}{\max(\text{Área Construida}, 1)}$$
3. **Índice de Ocupación Superficial ($IOS$):**
   $$IOS = \frac{\text{Área Construida}}{\text{Área Terreno}}$$
4. **Ratio de Desviación Respecto a la Mediana Veredal:**
   $$Ratio_{veredal} = \frac{V_{m2\_terreno, i}}{\text{Mediana}(V_{m2\_terreno, \text{vereda}})}$$

### Paso 4: Tratamiento de Asimetría Positiva (Skewness Correction)
Las distribuciones de precios y áreas inmobiliarias presentan un sesgo positivo severo (cola derecha muy larga con unas pocas propiedades multimillonarias que distorsionan los modelos de regresión y redes neuronales densas).
* **Solución Técnica:** Aplicar la transformación logarítmica natural:
  $$y^* = \ln(\text{Avalúo} + 1)$$
  $$x_{\text{área}}^* = \ln(\text{Área} + 1)$$
* Esto convierte la distribución exponencial en una curva aproximadamente gaussiana (normal), estabilizando el gradiente de descenso en el entrenamiento de la red neuronal.

### Paso 5: Imputación Espacial Inteligente (Spatial KNN Imputer)
* Si un predio carece de estrato o tiene un área construida no registrada pero cuenta con coordenadas geográficas ($X, Y$), **no se elimina la fila**.
* Se utiliza un modelo **K-Nearest Neighbors Espacial ($k=5$)** que busca los 5 predios vecinos más próximos dentro de la misma vereda de Cajicá e imputa la mediana local ponderada por el inverso de la distancia ($1/d$).

### Paso 6: Detección Multivariada de Errores con Isolation Forest
Previo a los modelos predictivos definitivos, se corre un `IsolationForest(contamination=0.03)` considerando simultáneamente:
$$[\ln(\text{Área Terreno}), \ln(\text{Área Construida}), \ln(\text{Avalúo}), Ratio_{veredal}, IOS]$$
Los predios con un *anomaly score* extremo pasan a formar parte del **Listado Preliminar de Predios Sospechosos de Error Catastral**.

---

## 6. CASOS DE BORDE Y ERRORES COMUNES A BUSCAR EN CAJICÁ

Durante la fase de limpieza, el algoritmo buscará programáticamente los 4 patrones de distorsión más denunciados por la comunidad de Cajicá:

```
  ┌─────────────────────────────────┬─────────────────────────────────┐
  │ Patrón 1: Falso Lote Comercial  │ Patrón 2: Invernadero Fantasma  │
  │ Predio de más de 1.000 m² con   │ Se liquida un invernadero o     │
  │ uso agrícola real pero con      │ establo con el avalúo por m² de │
  │ tarifa comercial de 11 por mil. │ vivienda de estrato 5/6.        │
  ├─────────────────────────────────┼─────────────────────────────────┤
  │ Patrón 3: La Quinta Fantasma    │ Patrón 4: El Error de Área      │
  │ Casa campesina tradicional de   │ Discrepancia mayor al 20% entre │
  │ autoconstrucción catalogada     │ la sumatoria de unidades        │
  │ como "Quinta Campestre / RUR-CAM" privadas y el área total del    │
  │ con avalúo inflado en 800 %.    │ terreno en planos.              │
  └─────────────────────────────────┴─────────────────────────────────┘
```

---

## 7. CRITERIOS DE ACEPTACIÓN PARA PASAR A LA FASE 2
El dataset se considerará **completamente depurado y apto para Inteligencia Artificial** cuando cumpla con los siguientes umbrales:
1. **0 % de duplicados** en identificadores prediales primarios.
2. **0 % de registros con valores de área o avalúo negativos o nulos no justificados**.
3. **100 % de los predios georreferenciados** asociados correctamente a una de las veredas o al casco urbano de Cajicá.
4. **Matriz de correlación limpia:** Factores de Inflación de la Varianza ($VIF < 5.0$) para evitar multicolinealidad severa entre variables predictoras.
5. **Informe de depuración generado:** Archivo auditable que resuma cuántos registros fueron corregidos, cuántos imputados y cuántos catalogados como presunto abuso catastral.
