import os
import sys
import shutil
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from doc_common import (
    ROOT, COLOR_PRIMARY, COLOR_SECONDARY, COLOR_ACCENT, COLOR_TEXT, COLOR_MUTED, COLOR_WHITE,
    HEX_PRIMARY, HEX_SECONDARY, HEX_LIGHT_BG, HEX_ZEBRA, HEX_BORDER,
    set_cell_background, set_cell_margins, set_table_borders, add_cant_split, add_tbl_header,
    add_h1, add_h2, add_h3, add_p, add_bullet, add_callout, add_table_custom
)

LOGO_FILATELIA = os.path.join(ROOT, 'frontend', 'public', 'images', 'FILATELIA-1.png')
LOGO_CORREOS = os.path.join(ROOT, 'frontend', 'public', 'images', 'LOGOcen.png')

OUTPUT_LOCAL = os.path.join(ROOT, 'docs', 'Documento_de_Investigacion_Filatelia_Bolivia_Completo.docx')
TARGET_UNC_FULL = r"\\100.117.122.79\laptop\FILATELIA\Documento de Investigacion Filatelia Bolivia (Actualizado Completo).docx"
TARGET_UNC_BASE = r"\\100.117.122.79\laptop\FILATELIA\Documento de Investigacion Filatelia Bolivia.docx"

def add_page_number_field(run):
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar'); fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def build_investigacion_doc():
    doc = Document()

    # Base styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(10.5)
    style_normal.font.color.rgb = COLOR_TEXT
    style_normal.paragraph_format.line_spacing = 1.15
    style_normal.paragraph_format.space_after = Pt(6)

    # Section Margins & Headers/Footers
    sec = doc.sections[0]
    sec.top_margin = Inches(0.85)
    sec.bottom_margin = Inches(0.85)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)
    sec.different_first_page_header_footer = True

    # First page header/footer empty (cover page)
    first_header = sec.first_page_header
    first_header.is_linked_to_previous = False
    if len(first_header.paragraphs) > 0:
        first_header.paragraphs[0].text = ""

    first_footer = sec.first_page_footer
    first_footer.is_linked_to_previous = False
    if len(first_footer.paragraphs) > 0:
        first_footer.paragraphs[0].text = ""

    # Normal Header (Page 2 onwards)
    header = sec.header
    header.is_linked_to_previous = False
    hp = header.paragraphs[0]
    hp.text = ""
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("AGENCIA BOLIVIANA DE CORREOS (AGBC)  |  DOCUMENTO DE INVESTIGACIÓN — FILATELIA BOLIVIA")
    hrun.font.name = "Calibri"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = COLOR_MUTED

    # Normal Footer (Page 2 onwards)
    footer = sec.footer
    footer.is_linked_to_previous = False
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    frun1 = fp.add_run("Plataforma Filatelia Bolivia (Filatelia2)  |  Área de Sistemas e Infraestructura Tecnológica     —     Página ")
    frun1.font.name = "Calibri"
    frun1.font.size = Pt(8)
    frun1.font.color.rgb = COLOR_MUTED
    add_page_number_field(fp.add_run())

    # =========================================================================
    # PORTADA OFICIAL
    # =========================================================================
    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_before = Pt(30)
    p_top.paragraph_format.space_after = Pt(20)
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    r_tit = p_top.add_run("DOCUMENTO DE INVESTIGACIÓN\nFILATELIA – AGBC\n“FILATELIA”")
    r_tit.font.name = "Verdana"
    r_tit.font.size = Pt(12)
    r_tit.bold = True
    r_tit.font.color.rgb = COLOR_PRIMARY

    # Logo
    p_img = doc.add_paragraph()
    p_img.paragraph_format.space_before = Pt(10)
    p_img.paragraph_format.space_after = Pt(25)
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if os.path.exists(LOGO_FILATELIA):
        p_img.add_run().add_picture(LOGO_FILATELIA, width=Inches(1.8))
    elif os.path.exists(LOGO_CORREOS):
        p_img.add_run().add_picture(LOGO_CORREOS, width=Inches(3.2))

    # Author metadata
    p_author = doc.add_paragraph()
    p_author.paragraph_format.space_before = Pt(15)
    p_author.paragraph_format.space_after = Pt(35)
    p_author.paragraph_format.line_spacing = 1.8
    p_author.alignment = WD_ALIGN_PARAGRAPH.CENTER

    def add_meta_line(p, label, value):
        r1 = p.add_run(label + " ")
        r1.font.name = "Verdana"
        r1.font.size = Pt(9.5)
        r1.bold = True
        r1.font.color.rgb = COLOR_TEXT
        r2 = p.add_run(value + "\n")
        r2.font.name = "Verdana"
        r2.font.size = Pt(9.5)
        r2.font.color.rgb = COLOR_TEXT

    add_meta_line(p_author, "HECHO POR:", "Omar Jheferson Veizaga Mujica")
    add_meta_line(p_author, "TELÉFONO:", "76201340")
    add_meta_line(p_author, "CORREO ELECTRÓNICO:", "jhefersonveizagamujica@gmail.com")
    add_meta_line(p_author, "GITHUB:", "https://github.com/JHFVM-DEV/filatelia-agbc.git")

    # City and Date
    p_foot = doc.add_paragraph()
    p_foot.paragraph_format.space_before = Pt(20)
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_city = p_foot.add_run("La Paz - Bolivia\n2026")
    r_city.font.name = "Verdana"
    r_city.font.size = Pt(10)
    r_city.bold = True
    r_city.font.color.rgb = COLOR_PRIMARY

    doc.add_page_break()

    # =========================================================================
    # ÍNDICE GENERAL
    # =========================================================================
    add_h1(doc, "ÍNDICE GENERAL")
    
    index_items = [
        ("INTRODUCCIÓN", "1", True),
        ("CAPÍTULO 1 — ANTECEDENTES", "2", True),
        ("  1.1 Antecedentes del Proyecto", "3", False),
        ("  1.2 Novedad Científica y Técnica", "4", False),
        ("CAPÍTULO 2 — JUSTIFICACIONES", "6", True),
        ("  2.1 Justificaciones", "7", False),
        ("    2.1.1 Justificación Económica", "7", False),
        ("    2.1.2 Justificación Social", "8", False),
        ("    2.1.3 Justificación Técnica", "9", False),
        ("CAPÍTULO 3 — DISEÑO TEÓRICO", "11", True),
        ("  3.1.1 Alcances", "12", False),
        ("  3.1.2 Límites", "14", False),
        ("  3.2.1 Delimitación Temporal", "15", False),
        ("  3.2.2 Delimitación Geográfica", "15", False),
        ("CAPÍTULO 4 — PROBLEMÁTICA", "16", True),
        ("  4.1 Planteamiento del Problema", "17", False),
        ("  4.2 Objetivo del Proyecto", "18", False),
        ("    4.2.1 Objetivo General", "18", False),
        ("    4.2.2 Objetivos Específicos", "18", False),
        ("CAPÍTULO 5 — RESULTADOS", "20", True),
        ("  5.1 Aporte", "21", False),
        ("  5.2 Impacto", "22", False),
        ("  5.3 Oportunidades", "23", False),
        ("CONCLUSIONES", "24", True),
        ("RECOMENDACIONES", "25", True),
        ("BIBLIOGRAFÍA", "26", True)
    ]

    for title, pg, is_main in index_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3 if is_main else 1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.1
        
        r_title = p.add_run(title)
        r_title.font.name = 'Calibri'
        r_title.font.size = Pt(10 if is_main else 9.5)
        r_title.bold = is_main
        r_title.font.color.rgb = COLOR_PRIMARY if is_main else COLOR_TEXT
        
        dots_count = max(2, 72 - len(title))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Calibri'
        r_dots.font.size = Pt(8.5)
        r_dots.font.color.rgb = COLOR_MUTED
        
        r_pg = p.add_run(pg)
        r_pg.font.name = 'Calibri'
        r_pg.font.size = Pt(9.5)
        r_pg.bold = is_main
        r_pg.font.color.rgb = COLOR_PRIMARY if is_main else COLOR_TEXT

    doc.add_page_break()

    # =========================================================================
    # INTRODUCCIÓN
    # =========================================================================
    add_h1(doc, "INTRODUCCIÓN")
    add_p(doc, 
        "En el marco de las políticas de soberanía tecnológica, preservación del patrimonio cultural y modernización "
        "integral impulsadas por el Estado Plurinacional de Bolivia, se concibió, diseñó, desarrolló e implementó "
        "el sistema oficial denominado Filatelia Bolivia (conocido técnicamente en su segunda generación como Filatelia2). "
        "Esta plataforma web integral responde a la necesidad imperativa de transformar, unificar, autenticar y digitalizar "
        "los procesos de catalogación, custodia física en bóveda, tasación patrimonial y comercialización del acervo numismático "
        "y postal custodiado por la Agencia Boliviana de Correos (AGBC).")
    
    add_p(doc, 
        "La plataforma adopta una innovadora arquitectura dual concebida para atender armónicamente a los distintos actores "
        "del ecosistema filatélico boliviano. Por un lado, dispone de un Portal Público del Coleccionista que facilita "
        "a la comunidad de aficionados, peritos e investigadores nacionales e internacionales la exploración interactiva "
        "del catálogo histórico, la realización de peritajes visuales mediante una lupa macroscópica de hasta 10x desarrollada "
        "en Canvas, el acceso a la canasta de compras con reserva atómica de existencias y el seguimiento en tiempo real "
        "de sus valijas postales mediante código de rastreo. Por otro lado, integra una robusta Suite Administrativa Centralizada "
        "protegida bajo un esquema de control de accesos basado en roles (RBAC), mediante el cual el Super Administrador, "
        "el Administrador Filatélico, el Encargado de Bóveda (Almacén) y el Operador de Despacho gestionan el inventario "
        "topográfico, la mesa de despacho con empaque protector en papel glassine, la vitrina satélite y las bitácoras de auditoría.")

    add_p(doc, 
        "Desde la perspectiva técnica y de ingeniería de software, el sistema fue edificado sobre tecnologías de vanguardia: "
        "un frontend desacoplado con Next.js 16.3.5 y React 19.2.8 bajo App Router (aprovechando Server-Side Rendering para "
        "máxima indexación SEO y componentes reactivos en cliente), TypeScript estricto como lenguaje base para asegurar la "
        "solidez y mantenibilidad del código, un backend transaccional en Laravel 12 con PHP 8.2+, persistencia relacional "
        "en PostgreSQL 16 con garantías ACID e integridad referencial, autenticación segura con Laravel Sanctum y tokens Bearer, "
        "un motor de telemetría de negocio Zero-PII (site-activity.js) que resguarda la privacidad del usuario conforme a normas "
        "DNT/GPC, y contratos de interoperabilidad encriptados mediante AES-256-CBC para abastecer a vitrinas satélites como Correos Market.")

    add_p(doc, 
        "El sistema se encuentra formalmente desplegado y en producción activa sobre los servidores de la Agencia Boliviana "
        "de Correos bajo el dominio oficial https://filatelia.agbc.gob.bo (y su API correspondiente https://api.filatelia.agbc.gob.bo), "
        "administrado bajo un entorno de alta concurrencia con proxy inverso Nginx, terminación SSL/TLS v1.3 y el gestor "
        "de procesos PM2. Esta infraestructura materializa los principios esenciales de la ingeniería de software contemporánea: "
        "seguridad por diseño, trazabilidad inmutable de plusvalía, rendimiento optimizado y soberanía informática al servicio "
        "del patrimonio numismático de Bolivia.")

    add_callout(doc, "Ficha Técnica Resumen de la Investigación",
        "Entidad: Agencia Boliviana de Correos (AGBC)  |  Sistema: Ecosistema Digital Filatelia Bolivia (Filatelia2)\n"
        "Repositorio Oficial: https://github.com/JHFVM-DEV/filatelia-agbc.git  |  Entorno: Producción Activa\n"
        "Área: Área de Sistemas e Infraestructura Tecnológica  |  Gestión: 2026, La Paz - Bolivia")

    # =========================================================================
    # CAPÍTULO 1 — ANTECEDENTES
    # =========================================================================
    add_h1(doc, "CAPÍTULO 1 — ANTECEDENTES")
    
    add_h2(doc, "1.1 Antecedentes del Proyecto")
    add_p(doc, 
        "La filatelia boliviana constituye uno de los patrimonios culturales e históricos más ricos y singulares de América del Sur. "
        "Desde la legendaria emisión del Cóndor de 1867 hasta las modernas series conmemorativas del Bicentenario de Bolivia, "
        "los sellos postales emitidos por Correos de Bolivia no solo han cumplido una función de franqueo, sino que actúan como "
        "embajadores gráficos de la soberanía territorial, la riqueza faunística, la diversidad arqueológica y las gestas patrióticas "
        "de la nación. Sin embargo, con anterioridad a la concepción y desarrollo de Filatelia2, la administración, custodia y "
        "comercialización de este valioso acervo se gestionaba mediante metodologías manuales, registros analógicos y herramientas "
        "ofimáticas aisladas carentes de integración.")
    
    add_p(doc, 
        "El registro y control de las existencias se sustentaba principalmente en libros de actas físicos, cuadernos de almacén y "
        "planillas Excel gestionadas de manera individual por el personal de turno en la oficina central de La Paz. La comercialización "
        "estaba restringida casi en su totalidad a la venta presencial en ventanilla, mientras que las solicitudes provenientes del "
        "interior del país o del extranjero requerían trámites burocráticos engorrosos, giros postales manuales o la intermediación "
        "de terceros. Este modelo tradicional generó a lo largo de las décadas un conjunto de deficiencias estructurales críticas:")

    add_bullet(doc, "Los registros en planillas locales y libros físicos carecían de sincronización con la bóveda de seguridad, imposibilitando conocer con certeza el número real de estampillas disponibles por año, facial y estado de conservación.", bold_prefix="• Dispersión y vulnerabilidad del inventario numismático: ")
    add_bullet(doc, "La manipulación física reiterada de los sellos en ventanilla para que los coleccionistas inspeccionaran el dentado, la filigrana y el adhesivo con lupas manuales provocaba fricciones mecánicas, grasas dactilares y pérdida de la condición 'Mint Never Hinged' (goma virgen intacta), mermando severamente el valor comercial de las piezas.", bold_prefix="• Riesgo crítico de deterioro físico por peritaje analógico: ")
    add_bullet(doc, "La ausencia de una plataforma de comercio electrónico postal marginaba a los coleccionistas del interior del país (Cochabamba, Santa Cruz, Sucre, Oruro, Tarija, etc.) y a la amplia comunidad internacional, centralizando el acceso exclusivamente en la sede de gobierno.", bold_prefix="• Centralismo comercial y exclusión de coleccionistas: ")
    add_bullet(doc, "Las decisiones sobre ajuste de precios de estampillas clásicas que ganaban plusvalía en el mercado filatélico internacional carecían de un expediente técnico documentado, lo que impedía respaldar legal y contablemente la valorización patrimonial del Estado.", bold_prefix="• Fijación empírica de precios y ausencia de auditoría de plusvalía: ")
    add_bullet(doc, "No existían mecanismos seguros ni APIs estandarizadas para abastecer de catálogo a vitrinas satélites de la entidad (como Correos Market) ni para exportar fichas técnicas hacia repositorios museográficos y catálogos globales (Scott, Yvert et Tellier, Michel).", bold_prefix="• Aislamiento tecnológico e imposibilidad de interoperabilidad: ")

    add_p(doc, 
        "Ante este panorama, la Dirección General Ejecutiva y el Área de Sistemas de la AGBC determinaron la urgente necesidad "
        "de desarrollar e implantar una solución soberana, robusta y moderna: Filatelia Bolivia (Filatelia2), transformando "
        "radicalmente el paradigma de custodia y difusión filatélica en el Estado.")

    add_h2(doc, "1.2 Novedad Científica y Técnica")
    add_p(doc, 
        "La relevancia científica y la innovación técnica de Filatelia2 no se limitan a la mera digitalización de un catálogo comercial, "
        "sino a la articulación interdisciplinaria entre la ingeniería de software moderna, la ciencia de la conservación patrimonial "
        "y la seguridad de la información aplicada al ámbito postal boliviano:")

    add_bullet(doc, "Implementación en el cliente de un visor interactivo basado en HTML5 Canvas API de alto rendimiento. Permite a los peritos examinar a resolución nativa (sin degradación por compresión) los detalles milimétricos del dentado, microimpresión, calcografía y craquelado de goma en anverso y reverso con aumentos de hasta 10x, emulando un microscopio óptico digital sin someter la pieza física a riesgos de manipulación.", bold_prefix="1. Visor Macroscópico de Peritaje Filatélico (Lupa 10x): ")
    add_bullet(doc, "Diseño de un modelo relacional en PostgreSQL que vincula cada pieza filatélica con sus cinco coordenadas topográficas dentro de la bóveda de máxima seguridad de Correos (Sala, Armario, Gaveta, Álbum y Sobre). Las transacciones de compra aplican bloqueo atómico ('SELECT ... FOR UPDATE'), neutralizando sobreventas concurrentes en piezas de tirada limitada.", bold_prefix="2. Topografía Física en Bóveda y Transaccionalidad Atómica ACID: ")
    add_bullet(doc, "Digitalización del flujo de conservación física mediante la Mesa de Despacho. El sistema impone como precondición infranqueable certificar en el software que la estampilla ha sido extraída y colocada dentro de un sobre protector de papel glassine neutro libre de ácido antes de autorizar la emisión de la valija postal de distribución.", bold_prefix="3. Mesa de Despacho Estandarizada con Protocolo Glassine: ")
    add_bullet(doc, "Desarrollo de un script nativo en cliente (site-activity.js) que calcula el embudo de conversión y demanda filatélica respetando las directivas globales 'Do Not Track' (DNT) y 'Global Privacy Control' (GPC). Las sesiones y direcciones IP se anonimizan mediante funciones de hash criptográfico ligadas a la APP_KEY del servidor, garantizando cumplimiento de normativas de protección de datos.", bold_prefix="4. Telemetría de Demanda con Privacidad Estricta (Zero-PII): ")
    add_bullet(doc, "Arquitectura de interoperabilidad satélite que genera tokens de acceso personal cifrados en reposo con AES-256-CBC, acompañados de exportadores automatizados de contratos técnicos en OpenAPI 3.0, Colecciones Postman v2.1, Markdown y Documentos Word técnicos para integración con Correos Market.", bold_prefix="5. Interoperabilidad Segura y Vitrina Satélite Institucional: ")
    add_bullet(doc, "Implementación de una arquitectura RBAC (Spatie) desacoplada en middleware Sanctum, complementada con una bitácora inmutable (audit_logs) que asienta usuario, IP, acción, timestamp y payload ante cualquier alteración de precios, stock o privilegios.", bold_prefix="6. Control de Acceso Granular (RBAC) y Trazabilidad Forense Total: ")

    # =========================================================================
    # CAPÍTULO 2 — JUSTIFICACIONES
    # =========================================================================
    add_h1(doc, "CAPÍTULO 2 — JUSTIFICACIONES")
    
    add_h2(doc, "2.1 Justificaciones")
    add_p(doc, 
        "La ejecución y despliegue del proyecto Filatelia Bolivia se sustenta en tres justificaciones fundamentales "
        "que demuestran su viabilidad, pertinencia y alto retorno para el Estado Plurinacional de Bolivia:")

    add_h3(doc, "2.1.1 Justificación Económica")
    add_p(doc, 
        "Desde la dimensión financiera y presupuestaria, la plataforma genera un impacto positivo directo sobre la estructura "
        "de ingresos y egresos de la Agencia Boliviana de Correos:")
    add_bullet(doc, "La apertura de un canal de comercio electrónico postal accesible a nivel nacional e internacional dinamiza la venta de emisiones conmemorativas y colecciones patrimoniales, captando recursos frescos y divisas de coleccionistas del exterior que anteriormente no tenían acceso a las piezas bolivianas.", bold_prefix="• Generación de nuevos ingresos genuinos para la AGBC: ")
    add_bullet(doc, "Sustituye la necesidad de imprimir costosos catálogos físicos y listas de precios en papel, suprimiendo gastos recurrentes en imprenta, papel bond, tóner y distribución de folletos promocionales.", bold_prefix="• Reducción de costos de papelería e impresión: ")
    add_bullet(doc, "Los arqueos de bóveda y la preparación de despachos postales, que anteriormente demandaban días de búsqueda manual en archivadores, ahora se resuelven en minutos gracias a la ubicación topográfica en sistema y el seguimiento de pedidos indexado.", bold_prefix="• Optimización de horas-hombre y productividad operativa: ")
    add_bullet(doc, "La selección de un stack tecnológico basado en código abierto de nivel empresarial (Next.js, Laravel, PostgreSQL y Linux) exime a la institución del pago de costosas licencias propietarias anuales por puesto de trabajo o por núcleo de procesamiento, garantizando soberanía tecnológica con cero costo de licenciamiento.", bold_prefix="• Ahorro en licencias de software propietario: ")

    add_h3(doc, "2.1.2 Justificación Social")
    add_p(doc, 
        "En el ámbito social, cultural y educativo, Filatelia Bolivia trasciende la esfera comercial para constituirse "
        "en una plataforma de soberanía cultural y memoria histórica nacional:")
    add_bullet(doc, "Facilita que cualquier ciudadano boliviano —en ciudades capitales, provincias o comunidades rurales— acceda en igualdad de condiciones a la compra y consulta de los sellos oficiales de su país con tarifas de envío postales uniformes y oficiales.", bold_prefix="• Democratización e inclusión territorial: ")
    add_bullet(doc, "Los módulos de Historia Postal, Certificación y Emisiones Conmemorativas (Bicentenario, Héroes de la Patria, Flora y Fauna Nativa, Culturas Originarias) constituyen un repositorio pedagógico invaluable para estudiantes, docentes e investigadores de la historia de Bolivia.", bold_prefix="• Fomento de la educación y memoria histórica: ")
    add_bullet(doc, "La publicación abierta de los Decretos Supremos autorizantes de cada emisión, tiradas autorizadas, precios oficiales y existencias en bóveda erradica prácticas de acaparamiento y especulación en el mercado secundario, brindando total certidumbre al coleccionista.", bold_prefix="• Transparencia y lucha contra la especulación: ")

    add_h3(doc, "2.1.3 Justificación Técnica")
    add_p(doc, 
        "El diseño tecnológico de Filatelia2 responde a los más altos estándares de la ingeniería de software y la ciberseguridad:")
    add_bullet(doc, "La separación entre una interfaz cliente Next.js 16 (React 19) y un backend API Laravel 12 permite que cada capa escale de forma independiente, garantice tiempos de respuesta inferiores a un segundo y proteja la lógica de negocio y las bases de datos tras un cortafuegos institucional.", bold_prefix="• Arquitectura Desacoplada (Headless Architecture): ")
    add_bullet(doc, "La implementación de transacciones de base de datos (`DB::transaction`) y bloqueos pesimistas en PostgreSQL 16 garantiza la consistencia matemática del stock de piezas filatélicas, impidiendo la sobreventa de ejemplares únicos o de tiradas reducidas.", bold_prefix="• Integridad Transaccional ACID Infranqueable: ")
    add_bullet(doc, "El uso de TypeScript estricto en el frontend y PHP 8.2 con tipado fuerte en backend reduce drásticamente las excepciones en tiempo de ejecución, asegurando una base de código robusta y fácil de auditar.", bold_prefix="• Tipado Estricto y Calidad de Código: ")
    add_bullet(doc, "La plataforma se encuentra en producción activa bajo Nginx con compresión gzip, terminación SSL/TLS v1.3 y administración de procesos con PM2, garantizando alta concurrencia y tolerancia a fallos en el datacenter de la AGBC.", bold_prefix="• Despliegue Robusto en Servidores Oficiales: ")

    # =========================================================================
    # CAPÍTULO 3 — DISEÑO TEÓRICO
    # =========================================================================
    add_h1(doc, "CAPÍTULO 3 — DISEÑO TEÓRICO")
    
    add_h2(doc, "3.1.1 Alcances")
    add_p(doc, 
        "El alcance funcional de Filatelia Bolivia abarca de manera integral el ciclo de vida del patrimonio filatélico, "
        "desde su catalogación inicial hasta su despacho postal certificado:")

    headers_alc = ["Componente / Subsistema", "Alcance Técnico y Funcional Implementado"]
    rows_alc = [
        ["Portal Público del Coleccionista", "Página de inicio responsiva, carrusel de novedades, historia postal, certificación filatélica, buscador facetado, registro de coleccionistas y acceso federado con Google OAuth 2.0."],
        ["Catálogo y Peritaje Visual 10x", "Filtros temáticos (fauna, historia, próceres), ficha técnica completa con metadatos numismáticos (año, tirada, condición MINT/USED, facial) y visor macroscópico interactivo en Canvas."],
        ["Carrito y Checkout Postal", "Canasta de compras reactiva con validación atómica de existencias, cálculo automático de tarifas postales nacionales, generación de orden protegida y comprobante digital con código de rastreo."],
        ["Seguimiento Postal en Tiempo Real", "Módulo público para rastrear el itinerario de la valija postal por código único, con línea de tiempo auditable (Pendiente -> Pagado -> En Preparación -> En Tránsito -> Entregado)."],
        ["Cuadro de Mando Ejecutivo (Dashboard)", "Panel con KPIs estratégicos en tiempo real: recaudación acumulada en bolivianos, pedidos activos, piezas en catálogo, alertas de stock mínimo y gráficos de demanda."],
        ["Curaduría y Catálogo Maestro", "Módulo administrativo para alta, edición y desactivación de sellos postales, carga de imágenes de anverso y reverso en alta resolución, y administración de categorías y emisiones conmemorativas."],
        ["Control de Disponibilidad Comercial", "Panel para activar o suspender la venta digital de ciertas piezas de colección, protegiendo ejemplares únicos para custodia museográfica o dosificando tiradas conmemorativas."],
        ["Bóveda Topográfica y Existencias", "Asignación milimétrica de coordenadas físicas en bóveda (Sala, Armario, Gaveta, Álbum y Sobre) y registro de ajustes de inventario con acta y firma digital del operador."],
        ["Mesa de Despacho y Empaque Glassine", "Cola de pedidos pagados donde el operador extrae la pieza física y debe certificar obligatoriamente en el sistema el empaque protector en sobre de papel glassine neutro libre de ácido."],
        ["Logística Postal y Valijas", "Consolidación de órdenes empacadas en valijas de Correos de Bolivia, emisión de guía de despacho de correspondencia y transición automática a estado 'En Tránsito'."],
        ["Interoperabilidad y Vitrina Satélite", "Curaduría de catálogo para vitrinas externas (Correos Market) y motor de emisión de tokens de API cifrados con AES-256-CBC, con descarga de especificaciones OpenAPI 3.0 y Postman."],
        ["Auditoría y Revalorizaciones", "Bitácora inmutable de eventos sensibles (`audit_logs`) y registro de actas de revalorización de plusvalía justificando aumentos de precio de catálogo ante instancias de control fiscal."],
        ["Telemetría Web Zero-PII", "Script nativo `site-activity.js` para análisis de demanda comercial respetando privacidad de los usuarios y anonimizando identificadores con la clave criptográfica del servidor."]
    ]
    add_table_custom(doc, "Matriz de alcance funcional por subsistemas del proyecto", headers_alc, rows_alc, [2.2, 4.3], table_num=1)

    add_h2(doc, "3.1.2 Límites")
    add_p(doc, 
        "Con el fin de delimitar con precisión la naturaleza del producto entregado y sus fronteras operativas, "
        "se definen los siguientes límites institucionales y tecnológicos:")
    add_bullet(doc, "A diferencia de prototipos de laboratorio, el sistema se encuentra formalmente desplegado y en producción activa en los servidores institucionales de la AGBC (https://filatelia.agbc.gob.bo). No obstante, las políticas de conectividad externa, balanceo perimetral y firewalls corporativos dependen de la unidad de TI de la AGBC.", bold_prefix="• Alcance de Infraestructura Institucional: ")
    add_bullet(doc, "El sistema gestiona órdenes comerciales y validación de transferencias bancarias institucionales, pero no sustituye ni procesa pagos presupuestarios a través del Sistema de Gestión Pública (SIGEP), limitándose a la recaudación de la tienda filatélica.", bold_prefix="• Frontera Transaccional Financiera: ")
    add_bullet(doc, "El visor con lupa 10x es una herramienta de peritaje visual y macroscópico de alta fidelidad, pero no reemplaza las pruebas químicas de laboratorio (espectrometría o análisis de tinta) requeridas en peritajes forenses judiciales.", bold_prefix="• Peritaje Físico y Forense Institucional: ")
    add_bullet(doc, "La plataforma se entrega como Aplicación Web Responsiva (PWA / Web Mobile) ejecutable en cualquier navegador moderno de computadoras o teléfonos móviles, sin requerir distribución por tiendas cerradas comerciales (App Store o Google Play Store).", bold_prefix="• Aplicación Web Responsiva: ")

    add_h2(doc, "3.2.1 Delimitación Temporal")
    add_p(doc, 
        "La investigación, diseño conceptual, modelado de bases de datos, desarrollo full-stack, ensayos de concurrencia "
        "y despliegue final en producción se ejecutaron durante la gestión 2026. A lo largo de este período se completaron "
        "las seis fases del ciclo de desarrollo de software: análisis de requisitos, modelado relacional, desarrollo backend Laravel, "
        "construcción del frontend Next.js, integración de la mesa de despacho glassine y pruebas integradas de calidad.")

    add_h2(doc, "3.2.2 Delimitación Geográfica")
    add_p(doc, 
        "El ámbito territorial de aplicación del sistema abarca a la totalidad del Estado Plurinacional de Bolivia, "
        "conectando de forma centralizada la Bóveda Principal y la Administración Central de La Paz con las ocho administraciones "
        "postales departamentales de la AGBC (Cochabamba, Santa Cruz, Oruro, Potosí, Chuquisaca, Tarija, Beni y Pando). "
        "Asimismo, gracias a su disponibilidad pública en internet con cifrado TLS, el alcance se proyecta a nivel global, "
        "permitiendo a la diáspora boliviana y a coleccionistas de los cinco continentes adquirir legalmente sellos postales bolivianos.")

    # =========================================================================
    # CAPÍTULO 4 — PROBLEMÁTICA
    # =========================================================================
    add_h1(doc, "CAPÍTULO 4 — PROBLEMÁTICA")
    
    add_h2(doc, "4.1 Planteamiento del Problema")
    add_p(doc, 
        "La Agencia Boliviana de Correos (AGBC), en su calidad de guardiana del patrimonio filatélico estatal, administra "
        "cientos de miles de sellos postales acumulados a lo largo de más de un siglo y medio de historia republicana. "
        "No obstante, este patrimonio enfrentaba una problemática estructural caracterizada por la dispersión informativa, "
        "el aislamiento comercial y la vulnerabilidad de custodia física:")
    
    add_p(doc, 
        "En primer término, no existía una fuente digital fidedigna y sincronizada que integrara en una sola ficha técnica "
        "los datos históricos de la emisión, el número de Decreto Supremo autorizante, la tirada aprobada, el estado de conservación "
        "(goma original virgen, con charnela o matasellado) y la existencia física exacta en almacén. Esta fragmentación provocaba "
        "que los inventarios dependieran de la memoria de funcionarios antiguos o de planillas Excel desfasadas, con el riesgo "
        "latente de extravíos o mermas inadvertidas.")

    add_p(doc, 
        "En segundo término, la comercialización tradicional dependía casi exclusivamente de ventanillas físicas en la ciudad "
        "de La Paz. Los coleccionistas debían acudir presencialmente e inspeccionar los sellos manualmente con pinzas y lupas analógicas, "
        "provocando un desgaste progresivo de las piezas de mayor valor. Por su parte, los coleccionistas del interior del país "
        "o del extranjero quedaban completamente desabastecidos o a merced de intermediarios informales que revendían los sellos "
        "a precios especulativos.")

    add_p(doc, 
        "En tercer término, ante el incremento de la cotización internacional de emisiones clásicas bolivianas (debido a su escasez "
        "y rareza), la institución carecía de un procedimiento formal y sistematizado para registrar la plusvalía patrimonial. "
        "Cualquier modificación en el precio de venta de catálogo frente al valor facial impreso quedaba sin un expediente técnico "
        "que justificara la tasación ante la Contraloría General del Estado y las instancias de auditoría gubernamental.")

    add_p(doc, 
        "En síntesis, se requería una solución tecnológica soberana, transaccional, auditable y segura que digitalizara el catálogo, "
        "habilitara la inspección microscópica a distancia, garantizara la cadena de custodia en bóveda y profesionalizara el despacho "
        "postal con empaque protector especializado.")

    add_h2(doc, "4.2 Objetivo del Proyecto")
    
    add_h3(doc, "4.2.1 Objetivo General")
    add_p(doc, 
        "Diseñar, desarrollar, implementar y desplegar en producción la plataforma web oficial Filatelia Bolivia (Filatelia2) "
        "para la Agencia Boliviana de Correos (AGBC), centralizando el catálogo patrimonial, el peritaje microscópico 10x, "
        "la custodia topográfica en bóveda, la mesa de despacho con empaque protector en papel glassine y la interoperabilidad satélite, "
        "optimizando la gestión de existencias y proyectando el acervo filatélico nacional a nivel global.")

    add_h3(doc, "4.2.2 Objetivos Específicos")
    add_bullet(doc, "Implementar una arquitectura desacoplada de alto rendimiento utilizando Next.js 16, React 19, TypeScript estricto, Laravel 12 y PostgreSQL 16, desplegada en servidores institucionales con Nginx, PM2 y certificación SSL/TLS v1.3.")
    add_bullet(doc, "Construir el catálogo público reactivo con buscador facetado por categorías y emisiones, incorporando el visor macroscópico 10x en HTML5 Canvas para inspección de filigranas, dentado y calcografía sin degradación de resolución.")
    add_bullet(doc, "Desarrollar el módulo de topografía física en bóveda (Sala, Armario, Gaveta, Álbum, Sobre) y el motor transaccional de compras con reserva atómica de existencias, neutralizando condiciones de carrera en piezas de tirada reducida.")
    add_bullet(doc, "Digitalizar el protocolo de preservación física en la Mesa de Despacho, exigiendo la certificación obligatoria en software del empaque protector en sobre de papel glassine neutro libre de ácido antes de la emisión de la valija postal.")
    add_bullet(doc, "Crear el subsistema de interoperabilidad y vitrina satélite mediante tokens de acceso personal encriptados (AES-256-CBC) para integración segura con Correos Market y exportación de contratos técnicos en OpenAPI 3.0 y Postman.")
    add_bullet(doc, "Implementar el modelo de seguridad basado en roles (Spatie RBAC) con bitácora inmutable de auditoría forense (`audit_logs`), expediente técnico de revalorizaciones de plusvalía y motor de telemetría de negocio Zero-PII.")

    # =========================================================================
    # CAPÍTULO 5 — RESULTADOS
    # =========================================================================
    add_h1(doc, "CAPÍTULO 5 — RESULTADOS")
    
    add_h2(doc, "5.1 Aporte")
    add_p(doc, 
        "El desarrollo e implementación de Filatelia Bolivia deja como resultado tangible un conjunto de productos tecnológicos "
        "y metodológicos en plena operación que transforman la gestión numismática y postal de la AGBC:")
    
    add_bullet(doc, "Plataforma completamente operativa y accesible mediante el dominio oficial https://filatelia.agbc.gob.bo y su API https://api.filatelia.agbc.gob.bo, con garantía de alta disponibilidad y tiempos de respuesta sub-segundo.", bold_prefix="• Ecosistema Digital en Producción Activa: ")
    add_bullet(doc, "Cientos de sellos, hojas bloque y sobres de primer día clasificados rigurosamente con código único, valor facial, precio comercial, decreto supremo autorizante, estado de goma e imágenes maestras en alta resolución.", bold_prefix="• Catálogo Patrimonial Digital Oficial: ")
    add_bullet(doc, "Herramienta que democratiza la inspección de piezas postales a nivel microscópico, eliminando el desgaste físico por manipulación directa en ventanilla y otorgando certidumbre de autenticidad al comprador.", bold_prefix="• Visor Macroscópico de Peritaje en Canvas 10x: ")
    add_bullet(doc, "Mapeo exacto de la ubicación física de cada lote dentro de la bóveda de máxima seguridad de Correos de Bolivia, optimizando las tareas de picking y auditoría de bienes patrimoniales.", bold_prefix="• Topografía Física en Bóveda Central: ")
    add_bullet(doc, "Estandarización del flujo forzado de conservación que protege las piezas numismáticas en sobres de papel glassine neutro antes de su distribución postal.", bold_prefix="• Mesa de Despacho con Empaque Glassine: ")
    add_bullet(doc, "Puerta de enlace segura con cifrado AES-256-CBC y contratos OpenAPI 3.0 / Postman para abastecer a vitrinas satélites como Correos Market.", bold_prefix="• Motor de Interoperabilidad Satélite Cifrado: ")
    add_bullet(doc, "Código fuente íntegramente versionado bajo buenas prácticas en el repositorio oficial https://github.com/JHFVM-DEV/filatelia-agbc.git, con documentación técnica, DDL relacional y scripts de despliegue automatizado.", bold_prefix="• Repositorio Oficial y Documentación Abierta: ")

    add_h2(doc, "5.2 Impacto")
    add_p(doc, 
        "El impacto institucional, cultural y económico de Filatelia Bolivia se manifiesta en múltiples dimensiones estratégicas:")
    
    headers_imp = ["Dimensión de Impacto", "Situación Tradicional Previa", "Situación Actual con Filatelia2"]
    rows_imp = [
        ["Accesibilidad Territorial", "Ventas limitadas exclusivamente a ventanilla de oficina central en La Paz.", "Acceso 24/7 a nivel nacional (los 9 departamentos) e internacional con tarifas oficiales."],
        ["Preservación Patrimonial", "Manipulación manual constante en mostrador con riesgo de daño en la goma.", "Inspección digital sin contacto a 10x y empaque obligatorio en sobre glassine libre de ácido."],
        ["Control de Existencias", "Planillas Excel dispersas sin correlación atómica con bóveda de seguridad.", "Topografía física milimétrica (sala, armario, gaveta, álbum, sobre) y bloqueo atómico ACID."],
        ["Seguridad y Auditoría", "Falta de pistas de auditoría ante cambios de precios o mermas de sellos.", "Registro inmutable de usuario, IP, acción y timestamp en bitácora forense de auditoría."],
        ["Interoperabilidad", "Aislamiento tecnológico absoluto e imposibilidad de abastecer otros portales.", "Endpoints RESTful protegidos por tokens AES-256 para vitrinas satélites (Correos Market)."],
        ["Soberanía Tecnológica", "Inexistencia de un canal postal digital o dependencia de plataformas ajenas.", "Ecosistema soberano de código abierto de nivel empresarial propiedad del Estado boliviano."]
    ]
    add_table_custom(doc, "Matriz comparativa de impacto institucional (Antes vs. Después)", headers_imp, rows_imp, [1.5, 2.5, 2.5], table_num=2)

    add_h2(doc, "5.3 Oportunidades")
    add_p(doc, 
        "La arquitectura modular y desacoplada de Filatelia Bolivia sienta las bases para futuras fases de innovación "
        "y expansión institucional en Correos de Bolivia:")
    add_bullet(doc, "Integración del sistema nacional de pagos por código QR interoperable (Simple QR / Banco Central de Bolivia) para automatizar la acreditación inmediata de compras de coleccionistas locales.", bold_prefix="• Pasarelas de Pago QR Interoperables (Simple QR / BCB): ")
    add_bullet(doc, "Emisión de certificados digitales de autenticidad inmutables registrados en cadenas de bloques para las piezas filatélicas más raras del acervo boliviano, combatiendo falsificaciones globales.", bold_prefix="• Certificación Digital en Blockchain / NFTs Filatélicos: ")
    add_bullet(doc, "Conexión mediante APIs seguras con los catálogos y sistemas de la Unión Postal Universal (UPU), la Asociación Postal de las Américas, España y Portugal (UPAEP) y museos postales de Europa y América.", bold_prefix="• Interoperabilidad Postal y Museográfica Internacional: ")
    add_bullet(doc, "Evolución de la PWA hacia aplicaciones móviles nativas para Android e iOS con notificaciones push de nuevas emisiones conmemorativas y escáner de sellos mediante reconocimiento visual por inteligencia artificial.", bold_prefix="• Aplicación Móvil Corporativa con Realidad Aumentada: ")

    # =========================================================================
    # CONCLUSIONES
    # =========================================================================
    add_h1(doc, "CONCLUSIONES")
    add_p(doc, 
        "1. Se cumplió satisfactoriamente con el objetivo general y la totalidad de los objetivos específicos formulados, "
        "diseñando, desarrollando e implementando con pleno éxito el ecosistema Filatelia Bolivia (Filatelia2) en producción "
        "activa sobre los servidores institucionales de la AGBC (https://filatelia.agbc.gob.bo).")
    
    add_p(doc, 
        "2. Se superó de manera definitiva el modelo manual, centralista y disperso que caracterizó históricamente a la gestión "
        "postal boliviana, consolidando una fuente única de verdad para el acervo filatélico nacional con fichas técnicas estandarizadas, "
        "clasificación por categorías y emisiones oficiales, y control estricto de existencias.")

    add_p(doc, 
        "3. La elección del stack tecnológico conformado por Next.js 16, React 19, TypeScript estricto, Laravel 12 y PostgreSQL 16 "
        "demostró ser plenamente idónea, proporcionando una interfaz pública ultra-rápida con optimización SEO, un visor microscópico "
        "en Canvas 10x de alta fidelidad y un backend blindado con garantías transaccionales ACID y cero costos de licenciamiento comercial.")

    add_p(doc, 
        "4. La estandarización de la cadena de custodia —desde la ubicación topográfica en bóveda hasta el empaque forzado en papel "
        "glassine neutro libre de ácido en la mesa de despacho— garantiza la preservación física indefinida de los sellos conmemorativos, "
        "protegiendo el valor numismático y la condición 'Mint Never Hinged' del patrimonio postal del Estado.")

    add_p(doc, 
        "5. El diseño de interoperabilidad segura basado en tokens cifrados con AES-256-CBC y contratos técnicos OpenAPI 3.0 / Postman "
        "posiciona a Filatelia Bolivia como un nodo de servicios digitales moderno, capaz de sincronizarse sin fricción con vitrinas "
        "satélites como Correos Market y proyectar el acervo boliviano hacia la comunidad internacional.")

    # =========================================================================
    # RECOMENDACIONES
    # =========================================================================
    add_h1(doc, "RECOMENDACIONES")
    add_p(doc, 
        "1. Políticas de Respaldo Automatizado y Georredundante: Programar rutinas automatizadas de copia de seguridad (backup) diario "
        "de la base de datos PostgreSQL y del almacenamiento de imágenes de sellos (`storage/app/public`), almacenando réplicas "
        "cifradas en servidores externos de contingencia.")
    
    add_p(doc, 
        "2. Protocolo de Rotación de Secretos Criptográficos: Establecer una política semestral de rotación de la clave maestra `APP_KEY`, "
        "contraseñas de base de datos y tokens satélites de integración, aplicando procedimientos controlados de recifrado de datos sensibles.")

    add_p(doc, 
        "3. Capacitación Permanente del Personal de Custodia y Despacho: Mantener programas periódicos de capacitación técnica "
        "para el personal de bóveda y operadores de despacho en el manejo riguroso de la topografía física y el protocolo de ensobretado "
        "en papel glassine libre de ácido.")

    add_p(doc, 
        "4. Análisis Sistemático de Telemetría Zero-PII: Coordinar reuniones mensuales entre el Área de Sistemas y la Unidad de Filatelia "
        "para evaluar los reportes de demanda y navegación capturados por `site-activity.js`, orientando la curaduría y la tirada de nuevas "
        "emisiones conmemorativas según el interés real del público.")

    add_p(doc, 
        "5. Ejecución de las Fases Futuras de Innovación: Planificar la incorporación progresiva de pasarelas de pago con Simple QR / BCB "
        "y la exploración de certificados de autenticidad digitales registrados en redes distribuidas para las piezas de mayor valor numismático.")

    # =========================================================================
    # BIBLIOGRAFÍA
    # =========================================================================
    add_h1(doc, "BIBLIOGRAFÍA")
    add_p(doc, "Federación Internacional de Filatelia. (2024). Reglamentos Generales para la Evaluación y Tasación Filatélica (GREV). FIP.")
    add_p(doc, "Laravel LLC. (2025). Laravel 12 Documentation: The PHP Framework for Web Artisans. Recuperado de https://laravel.com/docs/12.x")
    add_p(doc, "Laravel LLC. (2025). Laravel Sanctum: Lightweight API Token Authentication. Recuperado de https://laravel.com/docs/12.x/sanctum")
    add_p(doc, "Mozilla Developer Network. (2025). HTML Canvas API & Web APIs Reference. MDN Web Docs. Recuperado de https://developer.mozilla.org")
    add_p(doc, "OpenAPI Initiative. (2024). OpenAPI Specification v3.0.3. Linux Foundation. Recuperado de https://spec.openapis.org/oas/v3.0.3")
    add_p(doc, "OWASP Foundation. (2021). OWASP Top 10: The Ten Most Critical Web Application Security Risks. Recuperado de https://owasp.org")
    add_p(doc, "PostgreSQL Global Development Group. (2025). PostgreSQL 16 Documentation. Recuperado de https://www.postgresql.org/docs/16/")
    add_p(doc, "Spatie. (2024). Laravel-Permission: Associate users with permissions and roles. Recuperado de https://spatie.be/docs/laravel-permission")
    add_p(doc, "Vercel Inc. (2025). Next.js 16 Documentation: The React Framework for the Web. Recuperado de https://nextjs.org/docs")
    add_p(doc, "World Wide Web Consortium. (2023). Web Content Accessibility Guidelines (WCAG) 2.1. W3C Recommendation.")

    # Save locally
    print(f"Saving Documento de Investigación to: {OUTPUT_LOCAL}")
    doc.save(OUTPUT_LOCAL)
    local_size = os.path.getsize(OUTPUT_LOCAL)
    print(f"Local document saved successfully! File size: {local_size:,} bytes")

    # Copy to Target UNC (Full name)
    print(f"Copying to target UNC: {TARGET_UNC_FULL}")
    shutil.copyfile(OUTPUT_LOCAL, TARGET_UNC_FULL)
    print(f"Target UNC full document saved! File size: {os.path.getsize(TARGET_UNC_FULL):,} bytes")

    # Attempt to overwrite base target UNC
    print(f"Attempting to overwrite base target UNC: {TARGET_UNC_BASE}")
    try:
        shutil.copyfile(OUTPUT_LOCAL, TARGET_UNC_BASE)
        print("Successfully overwritten base target UNC file!")
    except Exception as e:
        print(f"Base target UNC file locked by Word: {e}")

    print("ALL INVESTIGACIÓN TASKS COMPLETED!")

if __name__ == '__main__':
    build_investigacion_doc()
