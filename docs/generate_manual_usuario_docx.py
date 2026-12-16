import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, hex_color):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="CCCCCC", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_manual_docx(output_path):
    doc = Document()
    
    # Configuración de página
    # Configuración de márgenes
    for section in doc.sections:
        section.top_margin = Inches(0.9)
        section.bottom_margin = Inches(0.9)
        section.left_margin = Inches(0.9)
        section.right_margin = Inches(0.9)
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
        
        # Header y Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("AGENCIA BOLIVIANA DE CORREOS  |  MANUAL DE USUARIO — FILATELIA2")
        hrun = hp.add_run("AGENCIA BOLIVIANA DE CORREOS (AGBC)  |  MANUAL DE USUARIO — FILATELIA2")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(120, 144, 156)
        
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Correos de Bolivia  |  Plataforma Oficial de Filatelia y Numismática  |  Edif. Centro de Comunicaciones, La Paz")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8)
        frun.font.color.rgb = RGBColor(140, 150, 160)

    # Colores
    COLOR_PRIMARY = RGBColor(11, 59, 96)       # #0B3B60
    COLOR_SECONDARY = RGBColor(217, 155, 0)    # #D99B00
    COLOR_TEXT = RGBColor(45, 55, 72)
    HEX_PRIMARY = "0B3B60"
    HEX_SECONDARY = "D99B00"
    HEX_LIGHT_BLUE = "F0F4F8"
    HEX_ZEBRA = "F8FAFC"
    HEX_BORDER = "CBD5E1"

    # Estilos de fuente base
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(10.5)
    style_normal.font.color.rgb = COLOR_TEXT
    style_normal.paragraph_format.line_spacing = 1.15
    style_normal.paragraph_format.space_after = Pt(4)

    # ================= PORTADA =================
    doc.add_paragraph().paragraph_format.space_before = Pt(30)
    doc.add_paragraph().paragraph_format.space_before = Pt(25)
    
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_inst = p_inst.add_run("ESTADO PLURINACIONAL DE BOLIVIA\nMINISTERIO DE OBRAS PÚBLICAS, SERVICIOS Y VIVIENDA\nAGENCIA BOLIVIANA DE CORREOS — AGBC")
    r_inst.bold = True
    r_inst.font.size = Pt(12)
    r_inst.font.color.rgb = COLOR_PRIMARY

    doc.add_paragraph().paragraph_format.space_before = Pt(20)
    doc.add_paragraph().paragraph_format.space_before = Pt(15)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = p_title.add_run("MANUAL DE USUARIO\nSISTEMA FILATELIA BOLIVIA\n“FILATELIA2”")
    r_title.bold = True
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = COLOR_PRIMARY

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(25)
    r_sub = p_sub.add_run("Guía Operativa Integral del Portal del Coleccionista y la Suite de Administración de Bóveda")
    p_sub.paragraph_format.space_after = Pt(20)
    r_sub = p_sub.add_run("Guía Gráfica y Operativa Integral del Portal del Coleccionista y la Suite Administrativa de Bóveda")
    r_sub.font.size = Pt(12)
    r_sub.font.color.rgb = COLOR_SECONDARY
    r_sub.italic = True

    # Imagen ilustrativa en portada si existe
    # Imagen en portada
    sample_stamp = r"frontend\public\images\stamps\sello-150-anos-primer-sello-postal-boliviano-2017.png"
    if os.path.exists(sample_stamp):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_after = Pt(25)
        p_img.paragraph_format.space_after = Pt(20)
        run_img = p_img.add_run()
        run_img.add_picture(sample_stamp, width=Inches(2.5))

    p_autor = doc.add_paragraph()
    p_autor.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_autor.paragraph_format.space_before = Pt(20)
    p_autor.paragraph_format.space_before = Pt(15)
    p_autor.paragraph_format.space_after = Pt(2)
    r_aut = p_autor.add_run("DESARROLLADO POR:\nLeonardo Doria Medina Ochoa\nAUXILIAR I DE SISTEMAS / DESARROLLADOR DE SOFTWARE")
    r_aut.bold = True
    r_aut.font.size = Pt(10)
    r_aut.font.color.rgb = COLOR_PRIMARY

    p_contacto = doc.add_paragraph()
    p_contacto.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cont = p_contacto.add_run(
        "Área de Sistemas e Infraestructura Tecnológica — AGBC\n"
        "Repositorio Oficial: https://github.com/JHFVM-DEV/filatelia-agbc.git\n"
        "La Paz - Bolivia\nGestión 2026"
    )
    r_cont.font.size = Pt(9.5)
    r_cont.font.color.rgb = RGBColor(100, 116, 139)

    doc.add_page_break()

    # ================= TABLA DE CONTENIDO =================
    p_toc_title = doc.add_paragraph()
    p_toc_title.paragraph_format.space_before = Pt(10)
    p_toc_title.paragraph_format.space_after = Pt(6)
    r_toc_title = p_toc_title.add_run("TABLA DE CONTENIDO DE LA GUÍA OPERATIVA")
    r_toc_title.bold = True
    r_toc_title.font.size = Pt(14)
    r_toc_title.font.color.rgb = COLOR_PRIMARY

    toc_items = [
        ("SECCIÓN I: PORTAL DEL COLECCIONISTA (INTERFAZ PÚBLICA)", [
            ("Paso 1", "Acceso Principal al Ecosistema Filatélico"),
            ("Paso 2", "Exploración y Filtrado Inteligente del Catálogo"),
            ("Paso 3", "Ficha Técnica y Peritaje Visual con Visor Lupa 10x"),
            ("Paso 4", "Gestión del Carrito de Compras y Verificación en Bóveda"),
            ("Paso 5", "Proceso de Checkout, Envío Nacional y Confirmación de Pedido"),
            ("Paso 6", "Seguimiento Público de Envíos (Tracking Postal AGBC)"),
            ("Paso 7", "Registro de Nuevos Coleccionistas e Inicio de Sesión"),
            ("Paso 8", "Panel de Perfil, Direcciones y Lista de Deseos (Wishlist)")
        ]),
        ("SECCIÓN II: SUITE DEL PANEL ADMINISTRATIVO (GESTIÓN DE BÓVEDA Y VENTAS)", [
            ("Paso 9", "Acceso Seguro al Panel Administrativo y Roles Institucionales"),
            ("Paso 10", "Cuadro de Mando (Dashboard Ejecutivo) y Estadísticas"),
            ("Paso 11", "Módulo de Gestión de Pedidos y Validación de Pagos"),
            ("Paso 12", "Curaduría del Catálogo Maestro y Edición de Piezas"),
            ("Paso 13", "Módulo de Disponibilidad Comercial de Compra"),
            ("Paso 14", "Administración de Categorías Filatélicas Oficiales"),
            ("Paso 15", "Módulo de Emisiones Conmemorativas y Decretos Supremos"),
            ("Paso 16", "Módulo de Bóveda, Inventario y Asignación Topográfica"),
            ("Paso 17", "Mesa de Despacho y Protocolo de Empaque en Papel Glassine"),
            ("Paso 18", "Control de Envíos, Valijas Postales y Despacho a Regionales"),
            ("Paso 19", "Módulo de Revalorizaciones Filatélicas y Plusvalía de Bóveda"),
            ("Paso 20", "Bitácora de Auditoría Integral (Audit Logs)"),
            ("Paso 21", "Cuadro de Mando de Telemetría y Métricas Web (DNT / GPC)"),
            ("Paso 22", "Curaduría de la Vitrina Correos Market (Portal Satélite)"),
            ("Paso 23", "Gestión de Tokens API y Exportación OpenAPI / Postman"),
            ("Paso 24", "Administración de Usuarios, Roles, Monitoreo Pulse y Rótulos QR")
        ])
    ]

    for section_title, steps in toc_items:
        p_sec = doc.add_paragraph()
        p_sec.paragraph_format.space_before = Pt(8)
        p_sec.paragraph_format.space_after = Pt(2)
        r_sec = p_sec.add_run(section_title)
        r_sec.bold = True
        r_sec.font.size = Pt(11)
        r_sec.font.color.rgb = COLOR_SECONDARY
        
        for step_code, step_desc in steps:
            p_st = doc.add_paragraph(style='List Bullet')
            p_st.paragraph_format.space_after = Pt(2)
            rst1 = p_st.add_run(f"{step_code}: ")
            rst1.bold = True
            rst1.font.color.rgb = COLOR_PRIMARY
            rst2 = p_st.add_run(step_desc)

    doc.add_page_break()

    # ================= MÉTODOS DE FORMATO =================
    # ================= FUNCIONES DE FORMATO =================
    def add_step_header(step_num, title, ruta, roles):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        
        r_num = p.add_run(f"Paso {step_num} – ")
        r_num.bold = True
        r_num.font.size = Pt(13)
        r_num.font.color.rgb = COLOR_SECONDARY

        r_tit = p.add_run(title)
        r_tit.bold = True
        r_tit.font.size = Pt(13)
        r_tit.font.color.rgb = COLOR_PRIMARY

        # Meta-tabla del paso
        t = doc.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(t, color=HEX_BORDER, sz="4")
        c0, c1 = t.rows[0].cells[0], t.rows[0].cells[1]
        c0.width, c1.width = Inches(3.3), Inches(3.4)
        set_cell_background(c0, HEX_LIGHT_BLUE)
        set_cell_background(c1, HEX_LIGHT_BLUE)
        set_cell_margins(c0, 60, 60, 100, 100)
        set_cell_margins(c1, 60, 60, 100, 100)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run("📍 Ruta: ")
        r0.bold = True
        p0.add_run(ruta).font.size = Pt(9)
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run("👥 Roles autorizados: ")
        r1.bold = True
        p1.add_run(roles).font.size = Pt(9)

        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_callout(box_type, text):
        t = doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = t.rows[0].cells[0]
        cell.width = Inches(6.7)
        set_cell_margins(cell, 80, 80, 120, 120)
        
        if box_type == "TIP":
            border_color = "059669" # Verde
            bg_color = "ECFDF5"
            prefix = "💡 Recomendación Práctica: "
            prefix_color = RGBColor(5, 150, 105)
        elif box_type == "SECURITY":
            border_color = "DC2626" # Rojo
            bg_color = "FEF2F2"
            prefix = "🔒 Control de Seguridad y Permisos: "
            prefix_color = RGBColor(220, 38, 38)
        else: # INFO
        else:
            border_color = "2563EB" # Azul
            bg_color = "EFF6FF"
            prefix = "📌 Procedimiento Operativo: "
            prefix_color = RGBColor(37, 99, 235)

        tblPr = t._tbl.tblPr
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'  <w:top w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
            f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
            f'  <w:bottom w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
            f'  <w:right w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
            f'  <w:insideH w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
            f'  <w:insideV w:val="none" w:sz="0" w:space="0" w:color="FFFFFF"/>'
            f'</w:tblBorders>'
        )
        tblPr.append(borders)
        set_cell_background(cell, bg_color)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r_pre = p.add_run(prefix)
        r_pre.bold = True
        r_pre.font.size = Pt(9.5)
        r_pre.font.color.rgb = prefix_color
        
        r_txt = p.add_run(text)
        r_txt.font.size = Pt(9.5)
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_image_if_exists(img_path, width_in=3.0, caption=""):
        if os.path.exists(img_path):
    def add_screenshot(img_rel_path, caption="", width_in=5.8):
        full_path = os.path.join(r"c:\Users\viver\Desktop\filatelia\Filatelia2\docs\screenshots", img_rel_path)
        if os.path.exists(full_path):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.keep_with_next = True
            r = p.add_run()
            r.add_picture(img_path, width=Inches(width_in))
            r.add_picture(full_path, width=Inches(width_in))
            
            if caption:
                pc = doc.add_paragraph()
                pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pc.paragraph_format.space_after = Pt(4)
                rc = pc.add_run(f"Figura: {caption}")
                pc.paragraph_format.space_before = Pt(1)
                pc.paragraph_format.space_after = Pt(6)
                rc = pc.add_run(f"Captura de Pantalla: {caption}")
                rc.font.size = Pt(8.5)
                rc.font.italic = True
                rc.font.color.rgb = RGBColor(100, 116, 139)

    # ================= PASO A PASO =================
    
    # ================= PASOS CON CAPTURAS =================

    # SECCIÓN I
    p_sec1 = doc.add_paragraph()
    p_sec1.paragraph_format.space_before = Pt(12)
    p_sec1.paragraph_format.space_before = Pt(10)
    p_sec1.paragraph_format.space_after = Pt(4)
    r_s1 = p_sec1.add_run("SECCIÓN I: GUÍA DEL PORTAL DEL COLECCIONISTA (INTERFAZ PÚBLICA)")
    r_s1.bold = True
    r_s1.font.size = Pt(14)
    r_s1.font.color.rgb = COLOR_PRIMARY

    # Paso 1
    add_step_header(1, "Acceso Principal al Ecosistema Filatélico", "http://localhost:3000 / https://filatelia.agbc.gob.bo", "Público General / Coleccionistas / Clientes")
    doc.add_paragraph(
        "Al ingresar al portal desde cualquier navegador web (Google Chrome, Microsoft Edge, Mozilla Firefox o Safari), "
        "el usuario es recibido por la portada interactiva oficial de Filatelia Bolivia. En esta pantalla principal se visualizan: "
        "Al ingresar al portal desde cualquier navegador web (Chrome, Edge, Firefox o Safari), "
        "el usuario visualiza la portada interactiva oficial de Filatelia Bolivia. En esta pantalla se presentan: "
        "el carrusel de emisiones patrias y conmemorativas, las categorías oficiales de colección, las cuatro piezas destacadas "
        "de la Vitrina Postal, los accesos a la historia numismática y la barra de navegación superior con buscador predictivo."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_callout("TIP", "La portada es completamente responsiva y se adapta automáticamente a teléfonos móviles, tabletas y monitores de escritorio en ultra alta definición.")
    add_screenshot("01_portada.png", "Paso 1: Portada principal oficial de Filatelia Bolivia y Vitrina Postal")
    add_callout("TIP", "La portada es completamente responsiva y se adapta automáticamente a teléfonos móviles, tabletas y computadoras de escritorio.")

    # Paso 2
    add_step_header(2, "Exploración y Filtrado Inteligente del Catálogo", "/catalogo", "Público General / Coleccionistas")
    doc.add_paragraph(
        "Al pulsar sobre la opción «Catálogo» en la barra de navegación superior, se accede a la galería general de piezas disponibles. "
        "El sistema incorpora una barra de herramientas lateral y superior que permite refinar la búsqueda al instante mediante los siguientes criterios:"
        "Al presionar sobre «Catálogo» en la barra de navegación superior, se accede a la galería de piezas postales. "
        "El sistema incorpora filtros laterales y superiores para refinar la búsqueda al instante por: categoría temática, "
        "condición filatélica (MINT_NH, MINT_LH, USED, FDC), rango de años y nivel de rareza (Común hasta Pieza de Museo)."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_paragraph("• Filtrado por Categoría: Selección de colecciones como Historia, Efemérides, Flora y Fauna, Soberanía o Arte.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Filtrado por Condición Filatélica: Sellos nuevos con goma original intacta (MINT_NH), con fijasellos leve (MINT_LH), matasellados (USED) o sobres de primer día de emisión (FDC).").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Filtrado por Nivel de Rareza: Común (COMMON), Escaso (SCARCE), Raro (RARE), Muy Raro (VERY_RARE) o Pieza de Museo (MUSEUM_PIECE).").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Buscador de Texto Libre: Permite localizar piezas ingresando su nombre, código de catálogo o año.").paragraph_format.space_after = Pt(4)
    add_callout("INFO", "Cada interacción con los filtros de categoría se registra de manera anónima y en tiempo real en el motor de telemetría institucional, permitiendo conocer las preferencias de los usuarios sin vulnerar su privacidad.")
    add_screenshot("02_catalogo.png", "Paso 2: Galería del catálogo con filtros temáticos, buscador y tarjetas de piezas")
    add_callout("INFO", "Cada interacción con los filtros de categoría se registra de manera anónima y en tiempo real en el motor de telemetría institucional, evaluando el interés del público sin vulnerar su privacidad.")

    # Paso 3
    add_step_header(3, "Ficha Técnica y Peritaje Visual con Visor Lupa 10x", "/catalogo/[slug]", "Público General / Peritos / Coleccionistas")
    doc.add_paragraph(
        "Al seleccionar cualquiera de los sellos postales del catálogo, se abre su Ficha Técnica Exhaustiva. Esta pantalla integra "
        "el Visor Macroscópico de Peritaje, una herramienta digital desarrollada en HTML5 Canvas que simula un microscopio filatélico:"
        "el Visor Macroscópico de Peritaje desarrollado en HTML5 Canvas que simula un microscopio filatélico óptico: "
        "permite alternar entre la imagen frontal del sello y la captura del reverso, y activar una lupa interactiva de 10 aumentos "
        "para examinar microimpresiones, filigranas y la trama del dentado."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_paragraph("1. Selector Anverso / Reverso: Permite alternar entre la imagen frontal del sello y la fotografía del reverso para inspeccionar el estado de la goma y posibles huellas.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("2. Lupa de Inspección 10x: Al pasar el cursor o el dedo sobre la pieza, se activa una ventana circular de aumento de 10x que revela la técnica de impresión (calcografía/offset), la trama del dentado y la filigrana sin pérdida de nitidez.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("3. Ficha Fila-Técnica: Desglosa el valor facial de emisión, precio comercial en bolivianos (Bs.), año de tiraje, dimensiones exactas (mm), tipo de papel, decreto supremo de respaldo y contexto histórico oficial.").paragraph_format.space_after = Pt(4)
    add_image_if_exists(r"frontend\public\images\stamps\sello-att-soberania-postal-y-telecomunicaciones-2015.png", 2.2, "Ficha técnica con visualización microscópica de sello conmemorativo")
    add_screenshot("03_ficha_tecnica.png", "Paso 3: Ficha técnica con visor macroscópico interactivo (Lupa 10x) y especificaciones")
    add_callout("TIP", "Si una pieza cuenta con stock cero, el botón de compra cambiará automáticamente al estado «AGOTADO». Si el administrador inhabilitó su venta pero conserva existencias, se mostrará como «No Disponible», permitiendo siempre la consulta educativa del sello.")

    # Paso 4
    add_step_header(4, "Gestión del Carrito de Compras y Verificación en Bóveda", "/catalogo y Carrito Lateral Flotante", "Público General / Coleccionistas")
    add_step_header(4, "Gestión del Carrito de Compras y Verificación en Bóveda", "/catalogo y Bandeja Lateral Flotante", "Público General / Coleccionistas")
    doc.add_paragraph(
        "En la ficha de la pieza disponible, el usuario selecciona la cantidad deseada mediante los controles numéricos y presiona «Añadir al Carrito». "
        "Se despliega inmediatamente la bandeja lateral interactiva con el resumen de ítems, precios unitarios, subtotales y el cálculo consolidado del pedido. "
        "El sistema valida en tiempo real la existencia en la bóveda de seguridad de Correos de Bolivia, impidiendo agregar cantidades superiores a las existencias físicas custodiadas."
        "El sistema valida en tiempo real las existencias en la bóveda de seguridad de Correos de Bolivia, impidiendo agregar cantidades superiores a las existencias custodiadas."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Paso 5
    add_step_header(5, "Proceso de Checkout, Envío Nacional y Confirmación de Pedido", "Modal de Checkout / Carrito", "Coleccionistas Registrados o Invitados")
    doc.add_paragraph(
        "Al pulsar «Iniciar Compra», el sistema despliega el formulario de liquidación postal. El comprador completa:"
        "Al presionar «Iniciar Compra», el sistema abre el formulario de liquidación postal. El comprador completa: "
        "datos del destinatario (nombre completo, correo, teléfono celular), departamento de entrega (cobertura en los 9 departamentos de Bolivia), "
        "ciudad y dirección exacta, seleccionando el método de pago (Pago QR, Transferencia Bancaria o Recojo en Bóveda Central). "
        "Al confirmar, el backend genera una transacción ACID en PostgreSQL con reserva de stock y código de orden oficial (ej. ORD-2026-1042)."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_paragraph("• Datos del Destinatario: Nombre completo, correo electrónico y número de celular para notificaciones.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Ubicación de Entrega: Departamento de destino (La Paz, Santa Cruz, Cochabamba, Oruro, Potosí, Chuquisaca, Tarija, Beni, Pando), ciudad y dirección exacta.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Modalidad de Pago: Transferencia Bancaria, Pago mediante Código QR o Pago/Recojo en Ventanilla Central.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Instrucciones Especiales: Notas aclaratorias para el empaque filatélico o referencias del domicilio.").paragraph_format.space_after = Pt(4)
    doc.add_paragraph(
        "Al presionar «Confirmar Pedido», el backend ejecuta una transacción atómica que reserva el stock en bóveda, "
        "asigna un código identificador único (ej. ORD-2026-1042) y coloca la orden en estado «PENDING» (Pendiente de Verificación de Pago)."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_callout("SECURITY", "La reserva de existencias se procesa bajo nivel de aislamiento ACID en PostgreSQL, asegurando que dos clientes simultáneos no puedan adquirir la misma pieza única.")

    # Paso 6
    add_step_header(6, "Seguimiento Público de Envíos (Tracking Postal AGBC)", "/catalogo y barra de tracking", "Público General / Coleccionistas")
    add_step_header(6, "Peritaje, Certificación y Guía de Autenticidad", "/certificacion", "Público General / Coleccionistas")
    doc.add_paragraph(
        "Cualquier comprador puede ingresar a la herramienta de seguimiento introduciendo su número de orden o código de rastreo. "
        "El sistema muestra la línea de tiempo oficial del paquete postal: Confirmación de Pago → Extracción de Bóveda → "
        "Empaque Protector en Papel Glassine → Despachado por Correos de Bolivia → En Tránsito → Entregado."
        "El módulo de certificación brinda a los usuarios toda la documentación técnica e institucional sobre los protocolos "
        "de peritaje numismático y filatélico aplicados por la Agencia Boliviana de Correos. Explica la metodología de autenticación "
        "de goma original (MINT), conservación física y verificación de emisión conforme a los Decretos Supremos del Estado."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("05_certificacion.png", "Paso 6: Módulo institucional de certificación y protocolos de peritaje filatélico")

    # Paso 7
    add_step_header(7, "Registro de Nuevos Coleccionistas e Inicio de Sesión", "/registro y Ventana Modal de Acceso", "Público General / Clientes")
    doc.add_paragraph(
        "El portal ofrece dos métodos seguros de inicio de sesión: autenticación tradicional mediante correo electrónico y contraseña "
        "cifrada con bcrypt, o acceso rápido mediante Google OAuth con un solo clic. El registro solicita nombre, país, teléfono institucional/personal "
        "y dirección predeterminada para agilizar compras futuras."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("06_registro.png", "Paso 7: Pantalla oficial de registro de usuarios y coleccionistas")

    # Paso 8
    add_step_header(8, "Panel de Perfil, Direcciones y Lista de Deseos (Wishlist)", "/profile", "Cliente Coleccionista Autenticado")
    add_step_header(8, "Historia Postal, Patrimonio Cultural y Difusión", "/historia", "Público General / Investigadores / Estudiantes")
    doc.add_paragraph(
        "Dentro de su perfil, el coleccionista puede actualizar sus datos de residencia, consultar el historial cronológico "
        "de todas sus adquisiciones pasadas, descargar comprobantes digitales y gestionar su Lista de Deseos (Wishlist), "
        "donde almacena piezas raras que planea adquirir en futuras emisiones."
        "Sección dedicada a la preservación y divulgación de la memoria postal de Bolivia. Resume la evolución histórica del correo "
        "desde los chasquis prehispánicos, las primeras emisiones del Cóndor de 1867, hasta las emisiones del Bicentenario de la República, "
        "conectando la historia patria con el catálogo digital."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("04_historia.png", "Paso 8: Módulo de historia postal y patrimonio filatélico boliviano")

    # SECCIÓN II
    doc.add_page_break()
    p_sec2 = doc.add_paragraph()
    p_sec2.paragraph_format.space_before = Pt(12)
    p_sec2.paragraph_format.space_before = Pt(10)
    p_sec2.paragraph_format.space_after = Pt(4)
    r_s2 = p_sec2.add_run("SECCIÓN II: SUITE DEL PANEL ADMINISTRATIVO (BÓVEDA, LOGÍSTICA Y CONTROL)")
    r_s2.bold = True
    r_s2.font.size = Pt(14)
    r_s2.font.color.rgb = COLOR_PRIMARY

    # Paso 9
    add_step_header(9, "Acceso Seguro al Panel Administrativo y Roles Institucionales", "/admin / /admin/login", "Personal Autorizado (Super Admin y Almacén)")
    add_step_header(9, "Acceso Seguro al Panel Administrativo y Roles Institucionales", "/admin", "Personal Autorizado (Super Admin y Almacén)")
    doc.add_paragraph(
        "El personal operativo y directivo accede a la suite de gestión a través de `/admin`. "
        "El personal institucional accede a la suite de gestión a través de `/admin`. "
        "El sistema valida las credenciales y aplica la política de privilegios mínimos según el rol asignado en la base de datos:"
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_paragraph("1. SUPER_ADMIN (admin@filatelia.bo): Acceso absoluto a todos los módulos: auditoría, revalorizaciones, usuarios, permisos, telemetría y llaves API.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("2. ADMIN_PRODUCTOS_ALMACEN (almacen@filatelia.bo): Restringido a catálogo de piezas, control de inventario de bóveda, disponibilidad comercial, categorías y mesa de despacho postal.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("3. CLIENTE: Bloqueado terminantemente ante cualquier intento de acceso al panel administrativo (Error 403 Forbidden).").paragraph_format.space_after = Pt(4)
    add_callout("SECURITY", "Se aconseja cambiar inmediatamente las contraseñas predeterminadas tras la puesta en marcha inicial.")
    doc.add_paragraph("• SUPER_ADMIN (admin@filatelia.bo): Control total de auditoría, revalorizaciones, usuarios, permisos, telemetría y llaves API.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• ADMIN_PRODUCTOS_ALMACEN (almacen@filatelia.bo): Gestión de catálogo de piezas, inventario topográfico de bóveda y mesa de despacho postal.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• CLIENTE: Denegado automáticamente ante cualquier ruta administrativa (Error 403 Forbidden).").paragraph_format.space_after = Pt(4)

    # Paso 10
    add_step_header(10, "Cuadro de Mando (Dashboard Ejecutivo) y Estadísticas", "/admin", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Al autenticarse, el sistema carga el panel de control central. En él se presentan indicadores clave de rendimiento (KPIs): "
        "recaudación total del mes (Bs.), cantidad de pedidos pendientes por empaque, total de piezas catalogadas, valorización "
        "patrimonial del stock custodiado en bóveda y accesos directos a las operaciones más recurrentes."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("07_admin_dashboard.png", "Paso 10: Dashboard central administrativo con KPIs ejecutivos y accesos rápidos")

    # Paso 11
    add_step_header(11, "Módulo de Gestión de Pedidos y Validación de Pagos", "/admin/pedidos", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Permite auditar cada orden de compra generada por los coleccionistas. El funcionario puede: "
        "filtrar por estado de orden o rango de fechas, revisar los comprobantes de depósito bancario o captura QR, y actualizar el estado: "
        "de «PENDING» a «PAYMENT_VERIFIED» para ordenar la preparación en bóveda, o «CANCELLED» para liberar el stock automáticamente."
        "de «PENDING» a «PAYMENT_VERIFIED» para autorizar la preparación física de la pieza, o «CANCELLED» para liberar el stock en bóveda."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("08_admin_pedidos.png", "Paso 11: Módulo de control y verificación de órdenes de compra filatélicas")

    # Paso 12
    add_step_header(12, "Curaduría del Catálogo Maestro y Edición de Piezas", "/admin/piezas", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Módulo de alta, baja y modificación de sellos postales. En el formulario se registran los atributos filatélicos oficiales: "
        "código de catálogo (Scott/Yvert), nombre de la emisión, valor facial, precio comercial, categoría asignada, año, rareza, "
        "dentado, tipo de papel, técnica de impresión y estado de conservación. Permite cargar fotografías en alta resolución "
        "de anverso y reverso con vista previa inmediata (archivos WebP, PNG o JPG de hasta 2 MB por lado)."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("09_admin_piezas.png", "Paso 12: Catálogo maestro de piezas postales y administración de fichas numismáticas")
    add_callout("TIP", "El sistema genera automáticamente nombres aleatorios seguros para las imágenes y elimina los temporales si se cancela la operación, garantizando la optimización del almacenamiento en servidor.")

    # Paso 13
    add_step_header(13, "Módulo de Disponibilidad Comercial de Compra", "/admin/disponibilidad", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Permite suspender o habilitar la venta de piezas sin ocultar su ficha del catálogo educativo. Incluye:"
        "Permite suspender o habilitar la venta de piezas sin ocultar su ficha del catálogo educativo. Incluye conmutadores individuales "
        "por sello, selección múltiple para aplicar acciones a lotes completos y un botón maestro de «Habilitar Todo» o «Deshabilitar Todo» "
        "con confirmación de seguridad para auditorías o mantenimientos de bóveda."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_paragraph("• Conmutador individual por cada sello (Habilitar / Deshabilitar).").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Selección múltiple para aplicar acciones en bloque a lotes de sellos.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Botón maestro de «Habilitar Todo» o «Deshabilitar Todo» con confirmación de seguridad para contingencias o mantenimiento de bóveda.").paragraph_format.space_after = Pt(4)
    add_callout("INFO", "Deshabilitar la compra de un sello no modifica sus existencias físicas en el inventario; únicamente desactiva el botón de adquisición en la tienda pública.")
    add_screenshot("10_admin_disponibilidad.png", "Paso 13: Panel de control de disponibilidad de compra y habilitación masiva")

    # Paso 14
    add_step_header(14, "Administración de Categorías Filatélicas Oficiales", "/admin/categorias", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Permite crear nuevas temáticas de colección, editar descripciones, slugs y el orden de aparición en el catálogo público y la portada. "
        "Laravel invalida de forma inmediata la caché pública ante cualquier cambio, reflejándose en los navegadores de los visitantes sin necesidad de reiniciar el servicio web. "
        "Por seguridad de datos, una categoría con sellos asociados no puede ser borrada hasta que sus piezas sean reasignadas."
        "Laravel invalida de forma inmediata la caché pública ante cualquier cambio, reflejándose en los navegadores de los visitantes sin necesidad de reiniciar el servicio web."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("11_admin_categorias.png", "Paso 14: Gestión de categorías filatélicas y sincronización con el catálogo público")

    # Paso 15
    add_step_header(15, "Módulo de Emisiones Conmemorativas y Decretos Supremos", "/admin/emisiones", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Registra las series oficiales aprobadas por el Estado Boliviano, vinculando la norma jurídica (Decreto Supremo o Resolución Ministerial), "
        "la fecha formal de matasellado inaugural y la reseña histórica del motivo conmemorativo."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("12_admin_emisiones.png", "Paso 15: Catálogo de emisiones conmemorativas y decretos de respaldo")

    # Paso 16
    add_step_header(16, "Módulo de Bóveda, Inventario y Asignación Topográfica", "/admin/inventario", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Constituye el núcleo de custodia patrimonial. Cada pieza postal cuenta con su ubicación topográfica registrada: "
        "Sala de Custodia (ej. Bóveda Central A), Armario Ignífugo (Armario 01), Gaveta de Seguridad (Gaveta G-03), Álbum Filatélico y Sobre Protector. "
        "Cualquier modificación manual de existencias genera obligatoriamente un registro en `inventory_movements` con el motivo (auditoría física, merma, donación) y usuario responsable."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("13_admin_inventario.png", "Paso 16: Inventario centralizado con asignación topográfica en bóvedas de seguridad")

    # Paso 17
    add_step_header(17, "Mesa de Despacho y Protocolo de Empaque en Papel Glassine", "/admin/mesa-despacho", "Encargado de Almacén / Logística")
    doc.add_paragraph(
        "Una vez verificado el pago de una orden, ingresa a la Cola de la Mesa de Despacho. "
        "El funcionario de bóveda retira la pieza, verifica visualmente su estado y ejecuta el protocolo obligatorio de conservación: "
        "empaque en sobre de papel glassine neutro libre de ácido para proteger la goma original contra la humedad y fricción. "
        "Al presionar el botón «Marcar Empaque en Glassine», la orden pasa a `PACKED_GLASSINE` con registro de fecha y carnet del operador."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("14_admin_mesa_despacho.png", "Paso 17: Mesa de despacho especializada y confirmación de empaque protector en papel glassine")

    # Paso 18
    add_step_header(18, "Control de Envíos, Valijas Postales y Despacho a Regionales", "/admin/despacho", "Encargado de Almacén / Despacho")
    doc.add_paragraph(
        "En esta etapa se asocia la valija o sobre protegido con la guía de transporte oficial de Correos de Bolivia. "
        "Se introduce el código de seguimiento nacional (ej. CP-BO-89234), se imprime la guía de remisión y el paquete se despacha "
        "a la central departamental correspondiente, actualizando el estado de la orden a `SHIPPED`."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("15_admin_despacho.png", "Paso 18: Despacho postal, asignación de guías de rastreo y entrega a transportista")

    # Paso 19
    add_step_header(19, "Módulo de Revalorizaciones Filatélicas y Plusvalía de Bóveda", "/admin/piezas (Acción Revalorizar)", "Exclusivo Super Administrador")
    doc.add_paragraph(
        "Permite ajustar el valor de cotización de una pieza cuando catálogos internacionales (Scott, Yvert, Michel) "
        "o peritajes oficiales determinan una mayor plusvalía por escasez o antigüedad. El sistema solicita el nuevo precio comercial, "
        "el motivo técnico de la revalorización y calcula de manera automática la ganancia patrimonial acumulada en bóveda (`vault_gain` = diferencia de precio × stock custodiado), "
        "almacenando el registro en la tabla histórica `price_revaluations`."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Paso 20
    add_step_header(20, "Bitácora de Auditoría Integral (Audit Logs)", "/admin/logs y /admin/audit-logs", "Exclusivo Super Administrador")
    doc.add_paragraph(
        "Proporciona un registro inmutable y cronológico de cada evento efectuado en el sistema: creación o modificación de sellos, "
        "cambios de stock, transiciones de estado de órdenes, altas de usuarios e intentos de acceso. "
        "Cada registro contiene: nombre del funcionario, rol institucional, acción ejecutada, valores previos, valores nuevos, dirección IP y User-Agent."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("16_admin_logs.png", "Paso 20: Bitácora inmutable de auditoría institucional y visor de registros")

    # Paso 21
    add_step_header(21, "Cuadro de Mando de Telemetría y Métricas Web (DNT / GPC)", "/admin/metricas", "Super Administrador (y usuarios con permiso de Reportes)")
    doc.add_paragraph(
        "Permite evaluar el rendimiento comercial y la demanda del público mediante gráficos interactivos y tablas dinámicas: "
        "visitas únicas, páginas vistas, las diez categorías y sellos más consultados, dispositivos (móvil/escritorio) y tasa de conversión de visitas a pedidos reales. "
        "El módulo actualiza datos automáticamente cada 30 segundos y permite exportar reportes en formato CSV."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("17_admin_metricas.png", "Paso 21: Métricas web, ranking de piezas más demandadas y embudo de conversión")
    add_callout("TIP", "El sistema respeta plenamente Do Not Track (DNT). Cuando un visitante navega en modo privado, sus visitas se computan únicamente en conteos estadísticos globales, sin asociar identificadores persistentes ni hashes.")

    # Paso 22
    add_step_header(22, "Curaduría de la Vitrina Correos Market (Portal Satélite)", "/admin/vitrina-portal", "Super Administrador / Encargado de Almacén")
    doc.add_paragraph(
        "Permite elegir con precisión cuáles piezas postales se expondrán en la portada del portal institucional externo de Correos de Bolivia. "
        "El operador selecciona los sellos, define el orden de presentación (1 a 4) y asigna un distintivo conmemorativo "
        "(ej. «COLECCIÓN OFICIAL», «PATRIMONIO CULTURAL», «EDICIÓN INSTITUCIONAL»), impactando de inmediato en el endpoint `/api/external/showcase`."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("18_admin_vitrina.png", "Paso 22: Módulo de selección y curaduría de la Vitrina Correos Market")

    # Paso 23
    add_step_header(23, "Gestión de Tokens API y Exportación OpenAPI / Postman", "/admin/api-keys", "Exclusivo Super Administrador")
    doc.add_paragraph(
        "Permite emitir llaves Bearer institucionales para conectar Filatelia2 con otros sistemas de la AGBC o museos nacionales. "
        "Las llaves se almacenan encriptadas con la `APP_KEY` del sistema. La pantalla ofrece botones de exportación con un solo clic "
        "para descargar la especificación técnica en formato OpenAPI 3.0 (Swagger), Colección Postman v2.1, Documentación Markdown y documento Word (.docx)."
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_screenshot("19_admin_api_keys.png", "Paso 23: Administración de tokens API institucionales y botones de exportación técnica")

    # Paso 24
    add_step_header(24, "Administración de Usuarios, Roles, Monitoreo Pulse y Rótulos QR", "/admin/users, /admin/roles-permisos, /admin/pulse, /admin/fichas-almacen", "Super Administrador / Almacén")
    doc.add_paragraph(
        "Cierre de la suite operativa integral que agrupa los módulos de soporte:"
        "Cierre de la suite operativa integral que agrupa los módulos de control administrativo, seguridad y soporte físico:"
    ).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    doc.add_paragraph("• Gestión de Usuarios y Permisos: Alta de funcionarios, asignación de roles y control granular de capacidades.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Monitoreo Pulse del Sistema: Supervisión de consumo de CPU, memoria de servidor, latencia de base de datos y tareas en cola.").paragraph_format.space_after = Pt(2)
    doc.add_paragraph("• Rótulos QR de Almacén: Emisión e impresión de fichas físicas con código QR para pegar en los sobres de bóveda, permitiendo al personal escanear con su celular y abrir la ficha digital inmediatamente.").paragraph_format.space_after = Pt(4)
    add_callout("TIP", "Para cualquier actualización de precios o inventario masivo desde la consola del servidor, recuerde utilizar el comando oficial: php artisan catalog:update-prices --apply.")
    doc.add_paragraph("1. Gestión de Usuarios: Alta y edición de funcionarios institucionales con asignación de roles.").paragraph_format.space_after = Pt(2)
    add_screenshot("20_admin_users.png", "Paso 24.1: Módulo de administración de usuarios institucionales")
    
    doc.add_paragraph("2. Roles y Permisos Spatie: Matriz de permisos granulares para el personal operativo.").paragraph_format.space_after = Pt(2)
    add_screenshot("21_admin_roles_permisos.png", "Paso 24.2: Matriz de roles y permisos del personal")

    doc.add_paragraph("3. Monitoreo Pulse del Sistema: Supervisión de consumo de CPU, memoria de servidor, latencia de base de datos y colas.").paragraph_format.space_after = Pt(2)
    add_screenshot("22_admin_pulse.png", "Paso 24.3: Monitoreo Pulse del estado de salud del servidor y base de datos")

    doc.add_paragraph("4. Rótulos QR de Almacén: Emisión e impresión de fichas físicas con código QR para pegar en los sobres de bóveda, permitiendo al personal escanear con su celular y abrir la ficha digital inmediatamente.").paragraph_format.space_after = Pt(2)
    add_screenshot("23_admin_fichas_almacen.png", "Paso 24.4: Generador de rótulos físicos con código QR para custodia en bóveda")

    # Guardar documento
    doc.save(output_path)
    print(f"Manual generado con éxito en: {output_path}")
    print(f"Manual con capturas generado con éxito en: {output_path}")

if __name__ == "__main__":
    out_file = r"c:\Users\viver\Desktop\filatelia\Filatelia2\docs\MANUAL_DE_USUARIO_FILATELIA_BOLIVIA.docx"
    out_file = r"c:\Users\viver\Desktop\filatelia\Filatelia2\docs\MANUAL_DE_USUARIO_FILATELIA_BOLIVIA_CON_CAPTURAS.docx"
    build_manual_docx(out_file)
    try:
        fallback_file = r"c:\Users\viver\Desktop\filatelia\Filatelia2\docs\MANUAL_DE_USUARIO_FILATELIA_BOLIVIA.docx"
        import shutil
        shutil.copy2(out_file, fallback_file)
        print("También actualizado:", fallback_file)
    except Exception as e:
        print("No se pudo sobreescribir el archivo original porque está abierto en Word:", e)
