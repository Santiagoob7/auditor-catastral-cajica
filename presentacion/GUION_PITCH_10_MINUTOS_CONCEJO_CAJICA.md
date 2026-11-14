# GUION DE PRESENTACIÓN EN VIVO (PITCH DE 10 MINUTOS)
## AUDIENCIA: SESIÓN PLENARIA DEL CONCEJO MUNICIPAL DE CAJICÁ, PERSONERÍA Y VEEDURÍAS
**Ponentes e Investigadores:** Santiago Buendía & Jorge Doncel  
**Rol:** Auditores Técnicos Independientes • Científicos de Datos y Defensores Ciudadanos  
**Tiempo estimado:** 10 Minutos exactos (con demostración en vivo de la plataforma)  
**Objetivo Político:** Lograr la radicación y aprobación de un Proyecto de Acuerdo Municipal de Alivio Tributario, suspensión de cobros coactivos y conformación de la Mesa Técnica de Revisión Catastral con la Agencia de Cundinamarca.

---

### MINUTO 0:00 - 02:00 | APERTURA: EL DRAMA HUMANO Y LA PARADOJA FISCAL DE CAJICÁ
*(El ponente se pone de pie, mira a los ojos a los concejales y abre sin diapositivas técnicas, hablando desde la realidad de la gente).*

> "Muy buenos días, honorable Presidente del Concejo, honorables concejales del municipio de Cajicá, señor Personero Municipal, secretarios de despacho y hermanos de las veredas de Chuntame, Canelón, Calahorra y Río Grande que hoy nos acompañan en las barras.
> 
> Mi nombre es Santiago Buendía y junto a mi compañero Jorge Doncel hemos liderado esta investigación técnica y pericial independiente. No representamos a ningún partido político, no trabajamos para ningún operador privado, ni venimos a cobrar un solo peso. Como cajiqueños y profesionales de la tecnología, no pudimos quedarnos de brazos cruzados viendo cómo nuestros abuelos y familias campesinas están recibiendo facturas del predial que superan en 300%, 400% y hasta 600% lo que pagaban el año pasado. Familias cuya tierra produce hortalizas y maíz, y a las que hoy el catastro multipropósito les cobra como si tuvieran una mansión campestre o un centro comercial.
> 
> Todos hemos escuchado en este recinto dos discursos opuestos: por un lado, la comunidad diciendo que el cobro es una injusticia y una confiscación; y por el otro, la administración diciendo que el catastro 'simplemente aplicó la ley' y que bajarse de ese recaudo quebraría las finanzas del municipio.
> 
> Señores concejales: **ambas partes han estado discutiendo a ciegas**. Por primera vez en la historia de Cajicá, la ciencia de datos, el análisis multivariado y la ingeniería se pusieron al servicio de la verdad. Hemos auditado, uno a uno, los **28.500 predios** del municipio. Y los datos oficiales no mienten: lo que ocurrió en Cajicá no fue una actualización técnica, fue un descalabro tributario con gravísimas violaciones a la ley."

---

### MINUTO 02:00 - 04:00 | EL 'SMOKING GUN': LA PRUEBA TÉCNICA ESTATAL
*(Se proyecta en la pantalla grande del Concejo la pantalla de KPIs y el Semáforo Territorial).*

> "Miren esta primera cifra que arroja la auditoría oficial cruzada con los datos de la Contraloría General y el CUIPO:
> 
> En Cajicá, el **69.4% de todo el impuesto predial del municipio lo está pagando el sector rural**. Es decir, 24 mil millones de pesos se le están cobrando a las veredas campesinas, mientras que todo el casco urbano consolidado aporta solo el 30.6%. ¿Cómo es posible que las familias rurales, que apenas representan el 35% de la población de Cajicá, carguen sobre sus hombros el 70% de la carga impositiva del municipio?
> 
> Pero fuimos más profundo. Aplicamos estándares internacionales de la IAAO (*International Association of Assessing Officers*). En cualquier catastro serio del mundo, la dispersión no puede superar el 20%. En Cajicá, las veredas de Chuntame y Canelón registran una dispersión del **47.9%**.
> 
> ¿Qué significa esto en cristiano? Que dos vecinos que tienen exactamente la misma tierra y la misma casa, uno está pagando $800.000 pesos y el de al lado está pagando $5 millones. 
> 
> Hemos identificado con modelos neuronales **3.924 predios en ALERTA ROJA CRÍTICA**. Son 511 hectáreas de tierra que acumulan más de **$51.000 millones de pesos en cobros inflados e injustificados**. Y no es una apreciación subjetiva; encontramos tres causas sistemáticas:
> 1. Reclasificaron a campesinos de vocación agropecuaria (tarifa del 4.5 por mil) como 'campestres' o 'comerciales' (9.5 y 11 por mil) sin haber puesto un pie en el predio.
> 2. Inflaron el valor de la tierra hasta en un 500% inventando zonas homogéneas inexistentes.
> 3. Hay inconsistencias físicas tan absurdas como predios donde el catastro dice que tienen más metros construidos que metros de lote."

---

### MINUTO 04:00 - 07:00 | DEMOSTRACIÓN EN VIVO: DE LA TEORÍA A LA EVIDENCIA INDIVIDUAL
*(El ponente abre en vivo la aplicación Streamlit en el navegador `http://localhost:8501` y navega a 'Consultar Mi Predio').*

> "Para que no crean que esto son números abstractos, entremos a la plataforma que corre 100% local en este computador.
> 
> Vamos al módulo **'Consultar Mi Predio'**. Tomemos un caso real de la vereda **Chuntame**, que hoy tiene a su propietario aquí presente en las barras: NPN `2512600000000CHU0000000000050000`.
> 
> *(Clic en buscar)*. Miren la pantalla:
> El sistema despliega de inmediato la alerta: 🔴 **ALERTA CRÍTICA: INCONSISTENCIA CATASTRAL SEVERA**.
> - Avalúo facturado 2026: **$485 millones de pesos**.
> - Avalúo justo estimado por la Inteligencia Artificial (modelo XGBoost con precisión del 97.4%): **$190 millones de pesos**.
> - El impuesto le subió un **+480%** en un solo año.
> 
> Concejales: **el Artículo 2 de la Ley 1995 de 2019 prohíbe taxativamente que a un predio rural o estrato 1 y 2 le suba el impuesto más del 50%**. ¡Aquí le subieron el 480%! Esto no es un cobro, es una flagrante violación a la ley colombiana.
> 
> Y lo más potente: si la familia no tiene plata para pagar un perito que le cobre $3 millones por hacer un estudio, la plataforma tiene este botón: **'Descargar Dictamen Pericial Oficial en PDF'**.
> *(El ponente hace clic en el botón de descarga en vivo y abre el PDF generado)*.
> 
> En 3 segundos, cualquier ciudadano de Cajicá tiene en sus manos un dictamen pericial de 2 páginas con el sustento algorítmico, los artículos legales de la Ley 1995, el Código Contencioso Administrativo y el petitorio redactado listo para firmar y radicar ante la Alcaldía."

---

### MINUTO 07:00 - 09:00 | LA SOLUCIÓN POLÍTICA: EL SIMULADOR DEL CONCEJO
*(El ponente pasa a la pestaña 'Simulador Fiscal para Concejales').*

> "Ahora bien: sé perfectamente cuál es la preocupación de la Secretaría de Hacienda y de ustedes como concejales: *'Si le ponemos un tope al predialazo y le devolvemos la tarifa justa a los campesinos, ¿se quiebra el municipio? ¿se cae el Plan de Desarrollo?'*.
> 
> La respuesta científica es **NO**. Y se los voy a demostrar en tiempo real con este **Simulador de Políticas Fiscales**.
> 
> Miren la pantalla: el recaudo actual presupuestado por Cajicá son **$35.186 millones de pesos**.
> Si ustedes aprueban hoy mismo un Acuerdo Municipal con las siguientes tres medidas:
> 1. Aplicar con rigor el **Tope de la Ley 1995 del 50% máximo** para predios rurales y estratos populares.
> 2. Restituir de oficio la tarifa del 4.5 por mil a los predios de vocación agropecuaria mal clasificados.
> 3. Compensar con un ajuste progresivo de apenas 1.5 por mil en los mega-condominios de estrato 6 y centros comerciales de alta renta.
> 
> Miren el resultado que arroja la simulación:
> - **Se benefician directamente más de 4.800 familias campesinas y trabajadoras de Cajicá**.
> - Cada familia ahorra en promedio **$1.850.000 pesos anuales**, salvándose del remate de su parcela.
> - ¿Y el recaudo municipal? El recaudo se mantiene en **$34.900 millones de pesos**. ¡La variación neta en el presupuesto municipal es de menos del **1.5%**! Una cifra que la Alcaldía absorbe perfectamente con cualquier superávit de tesorería o reducción de contratos de prestación de servicios superfluos.
> 
> Es mentira que Cajicá se quiebra si defendemos al campo. Lo que pasa es que era más fácil cobrarle a la brava al campesino que aplicar un esquema de justicia y equidad tributaria."

---

### MINUTO 09:00 - 10:00 | CIERRE CONTUNDENTE Y LLAMADO A LA ACCIÓN
*(El ponente cierra el computador, mira a la mesa directiva del Concejo y concluye con firmeza).*

> "Honorables concejales: 
> La tecnología que hoy les presento no es propiedad mía ni de ninguna empresa. Queda a total disposición del Concejo Municipal, de la Personería y de las Veedurías de forma 100% gratuita, local y transparente.
> 
> Hoy Cajicá tiene dos caminos:
> O seguir dándole la espalda a la gente mientras los juzgados se llenan de demandas de nulidad que el municipio va a perder y que le van a costar miles de millones en costas procesales...
> O asumir la valentía histórica de liderar la solución.
> 
> Por eso, les dejamos sobre la mesa tres propuestas inmediatas:
> 1. **Suspender inmediatamente los cobros coactivos y embargos** para los 3.924 predios en alerta roja mientras se revisan sus casos.
> 2. **Radicar un Proyecto de Acuerdo Municipal** que reglamente los topes de la Ley 1995 de 2019 y restituya la tarifa agropecuaria del 4.5 por mil.
> 3. **Conformar la Mesa Técnica de Veeduría Catastral**, utilizando este software para cotejar cada reclamo que radique la comunidad ante la Agencia Catastral.
> 
> La ingeniería, la ciencia de datos y la auditoría ciudadana al servicio del pueblo ya hicieron la tarea matemática. Ahora la decisión política y moral está en las manos de ustedes.
> 
> Muchas gracias."
