"""
Generador de Dictámenes Técnicos y Fichas Periciales en PDF
Utiliza ReportLab para emitir reclamaciones formales contra el 'Predialazo' de Cajicá.
"""

import io
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT, TA_JUSTIFY


def format_cop(valor: float) -> str:
    """Formatea valores monetarios en pesos colombianos."""
    return f"${valor:,.0f} COP".replace(",", ".")


def generate_audit_pdf(row: dict) -> bytes:
    """
    Genera un dictamen pericial completo en PDF listo para radicar
    ante la Secretaría de Hacienda de Cajicá o la Agencia Catastral de Cundinamarca.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Estilos tipográficos personalizados
    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=15,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#0B3B24")
    )
    subtitle_style = ParagraphStyle(
        "DocSubTitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#334155")
    )
    section_style = ParagraphStyle(
        "SectionHeader",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13,
        textColor=colors.HexColor("#166534"),
        spaceBefore=6,
        spaceAfter=3
    )
    body_style = ParagraphStyle(
        "BodyDark",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8,
        leading=11,
        alignment=TA_JUSTIFY,
        textColor=colors.HexColor("#1E293B")
    )
    table_text = ParagraphStyle(
        "TableText",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#1E293B")
    )
    table_bold = ParagraphStyle(
        "TableBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor("#0F172A")
    )
    alert_style = ParagraphStyle(
        "AlertText",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=8.5,
        leading=11.5,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#991B1B") if row.get("semaforo_alerta") == "ROJO" else colors.HexColor("#854D0E")
    )

    story = []

    # ENCABEZADO INSTITUCIONAL - MUNICIPIO DE CAJICÁ
    story.append(Paragraph("AUDITORÍA PREDIAL CIUDADANA • MUNICIPIO DE CAJICÁ", title_style))
    story.append(Paragraph("DICTAMEN TÉCNICO-PERICIAL Y SOLICITUD FORMAL DE REVISIÓN CATASTRAL", title_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph(
        "<b>Investigación y Peritaje Técnico:</b> Santiago Buendía & Jorge Doncel",
        subtitle_style
    ))
    story.append(Paragraph(
        "Fundamento Legal: Ley 1995 de 2019 (Art. 2) | Ley 1437 de 2011 (CPACA) | Res. IGAC 1040 de 2023 | Acuerdo Municipal 12 de 2020",
        subtitle_style
    ))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor("#15803D"), spaceBefore=2, spaceAfter=6))

    # METADATOS DEL DOCUMENTO
    fecha_actual = datetime.now().strftime("%d de %B de %Y")
    radicado_info = [
        [Paragraph(f"<b>Fecha de Emisión:</b> {fecha_actual}", table_text),
         Paragraph(f"<b>Expediente Predial NPN:</b> {row.get('codigo_predial_npn', 'N/A')}", table_bold)],
        [Paragraph("<b>Destinatario:</b> Secretaría de Hacienda de Cajicá / Agencia Catastral", table_text),
         Paragraph(f"<b>Código Catastral Anterior:</b> {row.get('codigo_anterior', 'N/A')}", table_text)]
    ]
    meta_table = Table(radicado_info, colWidths=[240, 300])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 6))

    # 1. IDENTIFICACIÓN Y MORFOLOGÍA DEL INMUEBLE
    story.append(Paragraph("1. INDIVIDUALIZACIÓN Y MORFOLOGÍA DEL PREDIO AUDITADO", section_style))
    info_predio = [
        [Paragraph("<b>Vereda / Barrio:</b>", table_text), Paragraph(str(row.get('vereda_barrio', 'N/A')), table_text),
         Paragraph("<b>Sector Territorial:</b>", table_text), Paragraph(str(row.get('sector', 'N/A')), table_text)],
        [Paragraph("<b>Área Terreno:</b>", table_text), Paragraph(f"{row.get('area_terreno_m2', 0):,.1f} m²", table_text),
         Paragraph("<b>Área Construida:</b>", table_text), Paragraph(f"{row.get('area_construida_m2', 0):,.1f} m²", table_text)],
        [Paragraph("<b>Estrato Socioeconómico:</b>", table_text), Paragraph(f"Estrato {row.get('estrato', 'N/A')}", table_text),
         Paragraph("<b>Condición de Propiedad:</b>", table_text), Paragraph(f"{row.get('condicion_propiedad', 'NO_PH')} ({row.get('nombre_copropiedad', 'Individual')})", table_text)],
        [Paragraph("<b>Destino Catastral Actual:</b>", table_text), Paragraph(f"<font color='#B91C1C'><b>{row.get('destino_economico_asignado', 'N/A')}</b></font>", table_text),
         Paragraph("<b>Destino Real Legítimo:</b>", table_text), Paragraph(f"<font color='#15803D'><b>{row.get('destino_economico_original', 'N/A')}</b></font>", table_text)],
    ]
    t_predio = Table(info_predio, colWidths=[120, 150, 120, 150])
    t_predio.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#94A3B8")),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FFFFFF")),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    story.append(t_predio)
    story.append(Spacer(1, 6))

    # 2. DICTAMEN DE SOBRECOSTO Y COMPARACIÓN LIQUIDATORIA
    story.append(Paragraph("2. CUADRO COMPARATIVO: FACTURACIÓN LIQUIDADA VS. MODELO DE AVALÚO JUSTO (IA)", section_style))

    avaluo_actual = float(row.get("avaluo_catastral_actual", 0))
    avaluo_justo = float(row.get("avaluo_esperado_ia", 0))
    sobrecosto_avaluo = float(row.get("sobrecosto_avaluo_cop", 0))

    impuesto_actual = float(row.get("impuesto_liquidado_actual", 0))
    impuesto_justo = float(row.get("impuesto_esperado_ia", 0))
    sobrecosto_impuesto = float(row.get("sobrecosto_impuesto_cop", 0))

    milaje_actual = float(row.get("tarifa_milaje_aplicada", 8.0))
    incremento_pct = float(row.get("incremento_impuesto_pct", 0))
    desviacion_ia_pct = float(row.get("desviacion_avaluo_ia_pct", 0))

    data_financiera = [
        [
            Paragraph("<b>Concepto Tributario</b>", table_bold),
            Paragraph("<b>Cobro Catastral 2026 (Liquidado)</b>", table_bold),
            Paragraph("<b>Modelo Justo IA (Equidad IAAO)</b>", table_bold),
            Paragraph("<b>Exceso / Sobrecosto Estimado</b>", table_bold),
        ],
        [
            Paragraph("Avalúo Catastral Base", table_text),
            Paragraph(format_cop(avaluo_actual), table_text),
            Paragraph(format_cop(avaluo_justo), table_text),
            Paragraph(f"<font color='#B91C1C'><b>+{format_cop(sobrecosto_avaluo)} (+{desviacion_ia_pct:.1f}%)</b></font>", table_text),
        ],
        [
            Paragraph("Tarifa Milaje Aplicada (Acuerdo 12/20)", table_text),
            Paragraph(f"{milaje_actual:.1f} ‰", table_text),
            Paragraph(f"{milaje_actual:.1f} ‰ (Sujeta a rectificación)", table_text),
            Paragraph("Sobreclasificación arancelaria", table_text),
        ],
        [
            Paragraph("<b>Total Impuesto Predial Liquidado</b>", table_bold),
            Paragraph(f"<b>{format_cop(impuesto_actual)}</b>", table_bold),
            Paragraph(f"<b>{format_cop(impuesto_justo)}</b>", table_bold),
            Paragraph(f"<font color='#B91C1C'><b>+{format_cop(sobrecosto_impuesto)}</b></font>", table_bold),
        ],
        [
            Paragraph("Incremento frente a vigencia anterior", table_text),
            Paragraph(f"<font color='#B91C1C'><b>+{incremento_pct:.1f}%</b></font>", table_text),
            Paragraph("Tope Legal Ley 1995: <b>≤ 50.0%</b>", table_text),
            Paragraph("<b>VIOLACIÓN DIRECTA DE TOPE LEGAL</b>", table_bold) if incremento_pct > 50 else Paragraph("Dentro de rango", table_text),
        ]
    ]

    t_fin = Table(data_financiera, colWidths=[150, 130, 130, 130])
    t_fin.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#166534")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#166534")),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#E2E8F0")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor("#FFFFFF"), colors.HexColor("#F8FAF8")]),
        ('TOPPADDING', (0, 0), (-1, -1), 2.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5),
    ]))
    story.append(t_fin)
    story.append(Spacer(1, 6))

    # 3. HALLAZGOS Y EVIDENCIA TÉCNICA PERICIAL
    story.append(Paragraph("3. DICTAMEN DE IRREGULARIDAD CATASTRAL Y EVIDENCIA TÉCNICA", section_style))

    semaforo = row.get("semaforo_alerta", "VERDE")
    indice_anomalia = float(row.get("indice_anomalia_ia", 0))
    inconsistencia = row.get("inconsistencia_detectada", "NINGUNA")
    justificacion = row.get("justificacion_ia", "Sin observaciones anómalas.")

    banner_color = "#FEE2E2" if semaforo == "ROJO" else ("#FEF3C7" if semaforo == "AMARILLO" else "#DCFCE7")
    border_color = "#DC2626" if semaforo == "ROJO" else ("#D97706" if semaforo == "AMARILLO" else "#16A34A")

    box_data = [
        [Paragraph(f"<b>NIVEL DE ALERTA: {semaforo} | ÍNDICE DE DESVIACIÓN TÉCNICA: {indice_anomalia:.1f}/100</b>", alert_style)],
        [Paragraph(f"<b>Tipología Forense:</b> {inconsistencia} &nbsp;&nbsp;|&nbsp;&nbsp; <b>Dictamen Técnico:</b> {justificacion}", body_style)],
        [Paragraph("<b>Sustento Metodológico:</b> La auditoría pericial desarrollada por los investigadores Santiago Buendía y Jorge Doncel, calibrada bajo estándares internacionales IAAO (R²=0.9744) y análisis multivariado, determinó que este inmueble exhibe una desproporción estadística anómala respecto al clúster homogéneo de su vereda, vulnerando los principios constitucionales de equidad horizontal y vertical.", body_style)]
    ]
    t_box = Table(box_data, colWidths=[540])
    t_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(banner_color)),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor(border_color)),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_box)
    story.append(Spacer(1, 6))

    # 4. FUNDAMENTACIÓN JURÍDICA
    story.append(Paragraph("4. FUNDAMENTOS JURÍDICOS PARA LA RECLAMACIÓN ADMINISTRATIVA", section_style))
    fundamento_text = (
        "<b>A. Vulneración del Límite Legal (Ley 1995 de 2019, Artículo 2):</b> Establece taxativamente que "
        "para los predios actualizados, el cobro del Impuesto Predial Unificado no podrá exceder del 50% "
        "del monto liquidado en la vigencia fiscal anterior en el sector rural y estratos 1 y 2, o la variación del IPC + 8 puntos. "
        "Todo cobro que supere dicho umbral constituye una vía de hecho fiscal sujeta a nulidad.<br/>"
        "<b>B. Falsa Motivación en Clasificación Catastral (Res. IGAC 1040 de 2023):</b> La readecuación forzada de predios con "
        "vocación agropecuaria o residencial modesta a tipologías comerciales o campestres sin visita predial vulnera el debido proceso catastral.<br/>"
        "<b>C. Principio de Justicia y Equidad Tributaria (Constitución Política, Art. 363):</b> El sistema tributario "
        "se funda en los principios de equidad, progresividad y no confiscatoriedad. Cobros desmedidos sobre pequeños y medianos propietarios vulneran la capacidad de pago del contribuyente."
    )
    story.append(Paragraph(fundamento_text, body_style))
    story.append(Spacer(1, 6))

    # 5. PETICIONES CONCRETAS (PETITUM)
    story.append(Paragraph("5. PETICIONES FORMALES (DERECHO DE PETICIÓN Y RECURSO DE RECONSIDERACIÓN)", section_style))
    peticiones_text = (
        "<b>PRIMERA:</b> Solicito la <b>revisión inmediata de oficio</b> del avalúo catastral asignado al inmueble "
        f"identificado con NPN <b>{row.get('codigo_predial_npn', '')}</b>.<br/>"
        "<b>SEGUNDA:</b> Se ordene la <b>reliquidación del Impuesto Predial Unificado</b> aplicando con rigor los topes "
        "legales del Artículo 2 de la Ley 1995 de 2019.<br/>"
        "<b>TERCERA:</b> Se rectifique el destino económico erróneo en el catastro multipropósito y se restablezca su vocación legal.<br/>"
        "<b>CUARTA:</b> Se decrete la <b>suspensión cautelar de los plazos de vencimiento y cobro coactivo</b> mientras se dirime la presente solicitud."
    )
    story.append(Paragraph(peticiones_text, body_style))
    story.append(Spacer(1, 14))

    # FIRMAS Y RADICACIÓN
    firma_data = [
        [
            Paragraph("____________________________________________<br/><b>Firma del Propietario / Contribuyente</b><br/>C.C.: ____________________ de ________________<br/>Teléfono: __________________________________<br/>Correo electrónico: ________________________", table_text),
            Paragraph("<b>SELLO DE RADICACIÓN ALCALDÍA / AGENCIA:</b><br/><br/>Radicado No.: _______________________________<br/>Fecha de Recibido: ______/______/2026<br/>Funcionario Receptor: _______________________", table_text)
        ]
    ]
    t_firma = Table(firma_data, colWidths=[270, 270])
    t_firma.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('BACKGROUND', (1, 0), (1, 0), colors.HexColor("#F1F5F9")),
    ]))
    story.append(KeepTogether([t_firma]))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "<font size='6.5' color='#64748B'>Expediente Pericial Ciudadano • Investigación y Modelado Técnico: <b>Santiago Buendía & Jorge Doncel</b> • Municipio de Cajicá, Cundinamarca • Vigencia Fiscal 2026</font>",
        ParagraphStyle("CreditosDoc", parent=styles["Normal"], alignment=TA_CENTER)
    ))

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
