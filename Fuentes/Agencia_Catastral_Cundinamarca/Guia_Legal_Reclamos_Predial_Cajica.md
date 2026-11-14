# MARCO LEGAL Y PROCEDIMIENTO DE RECLAMACIÓN CATASTRAL - CAJICÁ
**Aplicable a:** Predios urbanos y rurales del Municipio de Cajicá (Código DANE 25126)  
**Entidades competentes:** Gestor Catastral de Cajicá / IGAC / Secretaría de Hacienda Municipal

---

### 1. FUNDAMENTOS JURÍDICOS PARA EL RECLAMO
Cuando un avalúo catastral presenta incrementos desmedidos o errores de clasificación física o económica, el propietario puede ampararse en las siguientes normas:

1. **Ley 1995 de 2019 (Topes al Impuesto Predial Unificado):**
   - Establece límites máximos de incremento anual del impuesto predial (habitualmente la inflación + hasta 8 puntos porcentuales para predios que hayan sido objeto de actualización catastral).
   - *Excepción invocada por municipios:* Predios que cambiaron de uso (e.g. de rural a suburbano/comercial) o con nuevas construcciones. Por ello, los gestores catastrales reclasifican parcelas campesinas como "campestres" para eludir el tope de la Ley 1995.
2. **Resolución IGAC 1040 de 2023:**
   - Regula los procedimientos de formación, actualización y conservación catastral.
   - Define el trámite formal de **Revisión de Avalúo Catastral** cuando el avalúo fijado no demuestre correspondencia con el valor comercial real (el avalúo catastral por ley no debe superar el 60 % al 100 % del valor comercial).
3. **Ley 1437 de 2011 (CPACA - Código de Procedimiento Administrativo):**
   - Regula el Derecho de Petición (término de respuesta: 15 días hábiles).
   - Recursos de Ley contra la resolución que fija el avalúo:
     - **Recurso de Reposición:** Ante el mismo funcionario que expidió el avalúo (Gestor Catastral / Secretaría de Hacienda).
     - **Recurso de Apelación:** En subsidio ante el superior jerárquico o tribunal administrativo.

---

### 2. CAUSALES TÉCNICAS TÍPICAS IDENTIFICADAS EN CAJICÁ
Para que la reclamación prospere ante la Secretaría de Hacienda o el Gestor Catastral, debe fundamentarse en una de las siguientes causales técnicas:

* **Causal A: Error en la Destinación Económica (Uso del Suelo):**
  - Predio clasificado erróneamente como *Comercial* o *Recreacional/Campestre* cuando en la realidad material mantiene vocación agropecuaria tradicional (cultivos, huertas, pastoreo).
* **Causal B: Error en Áreas de Terreno o Construcción:**
  - Inconsistencias entre el levantamiento aerofotogramétrico y las escrituras públicas (e.g. contabilizar invernaderos, cobertizos plásticos o establos como metros cuadrados de vivienda de lujo).
* **Causal C: Desfase de Zona Homogénea Geoeconómica (ZHG):**
  - Asignación de un valor por metro cuadrado ($/m^2$) de suelo de condominio cerrado estrato 5/6 a un lote rural abierto sin vías pavimentadas ni servicios públicos completos.

---

### 3. ESTRUCTURA DE LA FICHA TÉCNICA QUE GENERARÁ NUESTRO SOFTWARE
La herramienta que estamos construyendo generará automáticamente el anexo técnico probatorio que contendrá:
1. Identificación del predio (Cédula catastral, vereda, matrícula inmobiliaria).
2. Avalúo fijado por el Gestor Catastral vs. Avalúo Teórico Justo calculado por la Red Neuronal / XGBoost.
3. Índice de Anomalía Catastral ($0 - 100\ \%$) y percentil respecto a los vecinos de la vereda.
4. Gráfico de Descomposición SHAP con la prueba matemática de la causal (ej: "85 % del sobrecosto atribuible a cambio de destino económico no probado en terreno").
5. Solicitud expresa de aplicación de topes de la Ley 1995 de 2019 e inspección física ocular al predio.
