from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'informes_filatelia'
LOGO = ROOT / 'frontend' / 'public' / 'images' / 'FILATELIA-1.png'
NAVY = '102542'
BLUE = '20539A'
GOLD = 'FECC36'
PALE = 'F6F8FB'
GREY = 'D9D9D9'

def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), color); tcPr.append(shd)

def border_cell(cell, color=GREY):
    tcPr = cell._tc.get_or_add_tcPr(); borders = tcPr.first_child_found_in('w:tcBorders')
    if borders is None:
        borders = OxmlElement('w:tcBorders'); tcPr.append(borders)
    for edge in ('top', 'left', 'bottom', 'right'):
        tag = 'w:' + edge; el = borders.find(qn(tag))
        if el is None: el = OxmlElement(tag); borders.append(el)
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '6'); el.set(qn('w:color'), color)

def cell_text(cell, text, bold=False, color='000000', size=9):
    cell.text = ''
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(2)
    r = p.add_run(str(text)); r.bold = bold; r.font.size = Pt(size); r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    border_cell(cell)

def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None: tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for m, v in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tcMar.find(qn('w:' + m))
        if node is None: node = OxmlElement('w:' + m); tcMar.append(node)
        node.set(qn('w:w'), str(v)); node.set(qn('w:type'), 'dxa')

def add_page_field(paragraph):
    paragraph.add_run('Página ')
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
    paragraph._p.append(fld)

def setup(doc, title):
    sec = doc.sections[0]
    sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0); sec.left_margin = Cm(2.35); sec.right_margin = Cm(2.35)
    normal = doc.styles['Normal']; normal.font.name = 'Aptos'; normal._element.rPr.rFonts.set(qn('w:ascii'), 'Aptos'); normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Aptos'); normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(7); normal.paragraph_format.line_spacing = 1.15
    for name, size, color in [('Title', 26, '000000'), ('Heading 1', 16, '000000'), ('Heading 2', 13, '000000'), ('Heading 3', 11, '000000')]:
        s = doc.styles[name]; s.font.name = 'Aptos Display' if name != 'Heading 3' else 'Aptos'; s._element.rPr.rFonts.set(qn('w:ascii'), s.font.name); s._element.rPr.rFonts.set(qn('w:hAnsi'), s.font.name); s.font.size = Pt(size); s.font.color.rgb = RGBColor.from_string(color); s.font.bold = True
        s.paragraph_format.space_before = Pt(16 if name != 'Heading 3' else 10); s.paragraph_format.space_after = Pt(7); s.paragraph_format.keep_with_next = True
    header = sec.header.paragraphs[0]; header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = header.add_run('FILATELIA BOLIVIA  |  CORREOS DE BOLIVIA'); r.font.size = Pt(8); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(BLUE)
    footer = sec.footer.paragraphs[0]; footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = footer.add_run('Documento institucional  |  '); fr.font.size = Pt(8); fr.font.color.rgb = RGBColor.from_string('666666')
    add_page_field(footer)

def cover(doc, kind, subtitle):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(45)
    if LOGO.exists(): p.add_run().add_picture(str(LOGO), width=Cm(3.2))
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(20)
    r = p.add_run(kind.upper()); r.bold = True; r.font.size = Pt(12); r.font.color.rgb = RGBColor.from_string(BLUE)
    p = doc.add_paragraph(style='Title'); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run('Filatelia Bolivia')
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run(subtitle); r.font.size = Pt(15); r.font.color.rgb = RGBColor.from_string(NAVY)
    doc.add_paragraph('')
    t = doc.add_table(rows=3, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    rows = [('Entidad', 'Correos de Bolivia'), ('Sistema', 'Plataforma Filatelia Bolivia'), ('Gestión', '2026')]
    for i, (a,b) in enumerate(rows):
        shade(t.cell(i,0), NAVY); cell_text(t.cell(i,0), a, True, 'FFFFFF', 9); cell_text(t.cell(i,1), b, False, '000000', 9)
        set_cell_margins(t.cell(i,0)); set_cell_margins(t.cell(i,1))
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before = Pt(42)
    r = p.add_run('La Paz Bolivia'); r.font.size = Pt(10); r.font.color.rgb = RGBColor.from_string('555555')
    doc.add_page_break()

def add_intro(doc, text):
    doc.add_heading('Introducción', 1); doc.add_paragraph(text)

def add_bullets(doc, items):
    for item in items: doc.add_paragraph(item, style='List Bullet')

def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers)); table.style = 'Table Grid'; table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, head in enumerate(headers):
        shade(table.cell(0,i), NAVY); cell_text(table.cell(0,i), head, True, 'FFFFFF', 8.5); set_cell_margins(table.cell(0,i))
    for r_i, row in enumerate(rows):
        cells = table.add_row().cells
        for i, val in enumerate(row):
            if r_i % 2 == 1: shade(cells[i], PALE)
            cell_text(cells[i], val, False, '000000', 8.5); set_cell_margins(cells[i])
    doc.add_paragraph('')
    return table

def manual():
    d = Document(); setup(d, 'Manual de usuario'); cover(d, 'Manual de usuario', 'Uso de la Plataforma Filatelia Bolivia')
    add_intro(d, 'Este manual explica el uso de la plataforma Filatelia Bolivia de Correos de Bolivia. Está dirigido a coleccionistas, personal de almacén y administradores. Describe las funciones públicas del catálogo, la gestión de cuenta y las operaciones del panel administrativo.')
    d.add_heading('1 Acceso y perfiles', 1)
    d.add_paragraph('Abra la dirección institucional de Filatelia Bolivia desde un navegador actualizado. Para adquirir piezas, guardar favoritos o consultar pedidos, ingrese con su cuenta o regístrese. El acceso administrativo depende del rol asignado.')
    add_table(d, ['Perfil', 'Funciones principales'], [
        ['Cliente o coleccionista', 'Consultar el catálogo, abrir fichas técnicas, guardar favoritos, gestionar el carrito, registrar pedidos y actualizar sus datos de contacto.'],
        ['Encargado de almacén', 'Gestionar piezas, imágenes, existencias, inventario, despacho, envíos, categorías y emisiones según los permisos asignados.'],
        ['Super administrador', 'Administrar usuarios, permisos, catálogo, vitrina externa, métricas, reportes, auditoría e integraciones.'],
    ])
    d.add_heading('2 Registro e inicio de sesión', 1)
    d.add_heading('2.1 Crear una cuenta', 2)
    add_bullets(d, ['Seleccione Registrarse desde la navegación principal.', 'Complete nombre, correo electrónico, contraseña, país, teléfono y dirección de entrega.', 'Acepta los términos y condiciones antes de enviar el formulario.', 'Verifique el correo si la plataforma solicita el código de confirmación.', 'Guarde una contraseña segura y no la comparta con otras personas.'])
    d.add_heading('2.2 Recuperar el acceso', 2)
    d.add_paragraph('En la pantalla de inicio de sesión seleccione Olvidé mi contraseña, ingrese su correo y siga el enlace o código que recibirá. Una vez dentro, puede revisar y completar sus datos desde Mi perfil.')
    d.add_heading('3 Explorar el catálogo', 1)
    d.add_paragraph('El catálogo muestra las piezas registradas por la administración. Las categorías se cargan desde el sistema: si se agrega, edita o elimina una categoría en el panel, el filtro público se actualiza automáticamente.')
    add_bullets(d, ['Use los filtros de categoría, condición, rareza, año y ordenamiento para acotar resultados.', 'Utilice el buscador por nombre, descripción o código de catálogo.', 'Seleccione Examinar pieza o la imagen para abrir la ficha técnica.', 'En la ficha revise código, emisión, valor facial, condición, rareza, dentado, técnica, papel, goma, imágenes y existencia.', 'Agregue piezas disponibles al carrito. Las piezas agotadas o no disponibles continúan visibles, pero no se pueden adquirir.'])
    d.add_heading('4 Carrito pedidos y seguimiento', 1)
    d.add_paragraph('Desde el carrito revise las piezas seleccionadas y sus cantidades. Confirme la información de contacto y entrega antes de registrar el pedido. El sistema valida la disponibilidad al momento de crear la orden para proteger el stock de bóveda.')
    add_bullets(d, ['Revise el monto y las piezas antes de confirmar.', 'Conserve el código de pedido y, si corresponde, el código de seguimiento.', 'Consulte el estado desde su cuenta o con la opción de rastreo disponible.', 'Los estados pueden incluir verificación en bóveda, embalaje glassine, despacho, tránsito, entrega o cancelación.'])
    d.add_heading('5 Gestión del catálogo para almacén y administración', 1)
    d.add_paragraph('Desde el panel administrativo, el menú Piezas permite crear, editar o retirar piezas. Para una pieza nueva registre como mínimo el nombre, código, categoría, emisión, precio, año, condición, rareza, descripción y stock. El formulario permite cargar la imagen frontal en JPG, PNG o WebP.')
    add_table(d, ['Módulo', 'Uso'], [
        ['Piezas', 'Alta y edición de fichas, imágenes, precios, stock, atributos técnicos y disponibilidad de compra.'],
        ['Categorías y emisiones', 'Organización temática y cronológica del acervo. Una categoría con piezas debe reasignarse antes de eliminarse.'],
        ['Inventario', 'Ajustes justificados de existencias y consulta del historial de movimientos.'],
        ['Mesa de despacho y envíos', 'Preparación, embalaje, guía postal y actualización del estado de las órdenes.'],
        ['Vitrina Correos Market', 'Selección y orden de piezas visibles para integraciones externas.'],
    ])
    d.add_heading('6 Disponibilidad de compra', 1)
    d.add_paragraph('La disponibilidad comercial y el stock son controles diferentes. Una pieza puede mantenerse visible en el catálogo y en la vitrina aun cuando la compra esté desactivada. Para una baja temporal, use el control de disponibilidad; para falta de unidades, ajuste el stock a cero. El cliente verá el botón No disponible o Agotado según corresponda.')
    d.add_heading('7 Métricas reportes y auditoría', 1)
    d.add_paragraph('El panel ejecutivo presenta visitas, páginas, categorías y sellos más consultados, así como indicadores de pedidos. Las visitas se registran al navegar, abrir una categoría o consultar una ficha. El módulo de auditoría conserva las acciones administrativas para revisión posterior.')
    d.add_heading('8 Recomendaciones de operación', 1)
    add_bullets(d, ['Compruebe datos, imagen y precio antes de publicar una pieza.', 'No elimine categorías ni emisiones hasta confirmar que no tienen piezas asociadas.', 'Use las funciones de disponibilidad para suspender ventas sin ocultar piezas históricas.', 'Verifique el inventario antes de despachar y registre cualquier ajuste con su motivo.', 'Cierre sesión al terminar, especialmente en equipos compartidos.'])
    return d

def investigation():
    d = Document(); setup(d, 'Documento de investigación'); cover(d, 'Documento de investigación', 'Plataforma Filatelia Bolivia')
    add_intro(d, 'Filatelia Bolivia es una plataforma web para catalogar, custodiar, difundir y comercializar piezas postales de colección. El proyecto articula un catálogo público para coleccionistas con un panel administrativo para la administración del acervo, la logística y el seguimiento operativo.')
    d.add_heading('Capítulo 1 Antecedentes', 1)
    d.add_heading('1.1 Contexto del proyecto', 2)
    d.add_paragraph('La gestión de piezas filatélicas requiere conservar datos históricos y técnicos junto con información comercial y de custodia. Cuando estos datos se mantienen en fuentes dispersas, se vuelve difícil sostener precios consistentes, conocer la existencia física, comunicar el estado de una orden y mostrar al público información verificable.')
    d.add_paragraph('La plataforma propone una fuente operativa para piezas, categorías, emisiones, inventario, órdenes, envíos y métricas de consulta. El catálogo conserva la visibilidad de las piezas aunque no estén disponibles para compra, lo que permite tratar el sistema como vitrina patrimonial además de canal de adquisición.')
    d.add_heading('1.2 Aporte técnico', 2)
    add_bullets(d, ['Catálogo filatélico con fichas técnicas, imágenes y atributos de conservación.', 'Control de stock con movimientos de inventario y validación transaccional durante la creación de pedidos.', 'Disponibilidad de compra independiente de la visibilidad pública de cada pieza.', 'Administración dinámica de categorías y emisiones que alimenta los filtros del catálogo.', 'Vitrina seleccionable para integraciones externas y enlaces directos a fichas o compra.', 'Métricas de visitas por página, categoría y pieza para la toma de decisiones.'])
    d.add_heading('Capítulo 2 Justificación', 1)
    d.add_heading('2.1 Justificación institucional', 2)
    d.add_paragraph('Una plataforma especializada permite que el acervo se presente con una descripción uniforme, disponible para usuarios interesados sin perder el control administrativo sobre las piezas y su custodia. También facilita la separación de responsabilidades entre administración general, almacén y coleccionistas.')
    d.add_heading('2.2 Justificación técnica', 2)
    d.add_paragraph('El proyecto adopta una arquitectura web separada en frontend y API. Esta elección permite que el catálogo responda a distintos canales, incluida la vitrina externa, mientras que las reglas de inventario, pedidos, permisos y auditoría se mantienen en el backend.')
    d.add_heading('2.3 Justificación operativa', 2)
    d.add_paragraph('El sistema reduce la duplicación de datos al concentrar precios, códigos, imágenes y existencias. Los cambios en categorías se propagan al catálogo y los eventos de navegación permiten identificar los intereses de los visitantes sin depender de registros manuales.')
    d.add_heading('Capítulo 3 Alcance y límites', 1)
    d.add_heading('3.1 Alcance funcional', 2)
    add_table(d, ['Componente', 'Alcance'], [
        ['Portal público', 'Catálogo, filtros, búsqueda, ficha técnica, lupa, favoritos, carrito, cuenta, pedidos y rastreo.'],
        ['Administración', 'Usuarios, roles, productos, imágenes, categorías, emisiones, precios, disponibilidad, inventario, despacho, envíos, vitrina y reportes.'],
        ['Analítica', 'Registro de visitas y rankings de páginas, categorías y sellos consultados.'],
        ['Integración externa', 'Consulta de piezas seleccionadas y enlaces directos hacia el catálogo.'],
    ])
    d.add_heading('3.2 Límites', 2)
    add_bullets(d, ['La plataforma no reemplaza los procedimientos de conservación física ni la verificación pericial institucional.', 'Los precios, existencias y disponibilidad deben ser mantenidos por personal autorizado.', 'La confirmación de pagos y la entrega física dependen de los procedimientos operativos definidos por Correos de Bolivia.', 'La información estadística se genera desde eventos registrados a partir de la habilitación de las métricas.'])
    d.add_heading('Capítulo 4 Problemática y objetivos', 1)
    d.add_heading('4.1 Problema', 2)
    d.add_paragraph('El problema central es la necesidad de administrar un catálogo filatélico con datos técnicos, históricos y comerciales de manera consistente, al mismo tiempo que se controla la disponibilidad física de las piezas y se ofrece una experiencia pública de consulta y adquisición.')
    d.add_heading('4.2 Objetivo general', 2)
    d.add_paragraph('Desarrollar una plataforma web para la gestión integral del acervo filatélico de Correos de Bolivia, con catálogo público, control administrativo, logística de pedidos y métricas de consulta.')
    d.add_heading('4.3 Objetivos específicos', 2)
    add_bullets(d, ['Centralizar piezas, emisiones, categorías, imágenes y atributos filatélicos.', 'Permitir al coleccionista descubrir, consultar y adquirir piezas disponibles.', 'Controlar existencias, disponibilidad comercial, preparación y despacho de pedidos.', 'Aplicar control de acceso según rol y mantener trazabilidad de acciones administrativas.', 'Ofrecer integración de vitrina y analítica útil para decisiones de administración.'])
    d.add_heading('Capítulo 5 Resultados esperados', 1)
    d.add_paragraph('El resultado es una base técnica y operativa para publicar el catálogo original, actualizar precios con un proceso controlado y sostener la información de piezas desde el panel. La disponibilidad de compra puede administrarse sin ocultar piezas relevantes para investigación o consulta, mientras que las métricas aportan evidencia sobre la navegación y el interés del público.')
    d.add_heading('Conclusiones', 1)
    d.add_paragraph('Filatelia Bolivia integra el valor patrimonial del sello con controles de catálogo, inventario y operación. Su diseño modular permite ampliar categorías, emisiones, piezas e integraciones sin transformar la estructura pública del catálogo.')
    d.add_heading('Recomendaciones', 1)
    add_bullets(d, ['Mantener un proceso de revisión de datos antes de publicar cada pieza.', 'Realizar respaldos periódicos de la base de datos y del almacenamiento de imágenes.', 'Capacitar a administración y almacén en el uso de inventario, disponibilidad y despacho.', 'Revisar las métricas junto con los reportes de pedidos para orientar curaduría y difusión.'])
    return d

def technical():
    d = Document(); setup(d, 'Documento técnico'); cover(d, 'Documento técnico', 'Arquitectura y operación de Filatelia Bolivia')
    add_intro(d, 'Este documento describe la arquitectura, los componentes, los flujos principales y la operación técnica de Filatelia Bolivia. Está dirigido a personal de desarrollo, administración técnica y responsables de soporte que requieran desplegar, mantener o evolucionar la plataforma.')
    d.add_heading('Capítulo 1 Descripción general', 1)
    d.add_heading('1.1 Propósito y usuarios', 2)
    d.add_paragraph('El sistema reúne catálogo público, cuentas de coleccionista, pedidos, inventario, logística, vitrina externa y administración. Opera con tres perfiles oficiales: super administrador, encargado de productos y almacén, y cliente. Los permisos se aplican en las rutas administrativas del backend.')
    d.add_heading('1.2 Stack tecnológico', 2)
    add_table(d, ['Capa', 'Tecnología'], [
        ['Frontend', 'Next.js 16.3.5, React 19.2.8, TypeScript y Tailwind CSS.'],
        ['Backend', 'Laravel 12, PHP 8.2 o superior y Laravel Sanctum.'],
        ['Base de datos', 'PostgreSQL con migraciones y relaciones referenciales.'],
        ['Autorización', 'Spatie Laravel Permission con roles y permisos.'],
        ['Imágenes', 'Almacenamiento público de Laravel y optimización desde el cliente con Next Image.'],
        ['Ejecución', 'Nginx o Apache, PHP FPM y un proceso Next.js administrado por PM2 o systemd.'],
    ])
    d.add_heading('1.3 Arquitectura', 2)
    d.add_paragraph('El navegador consume la aplicación Next.js. Las rutas /api y /storage pueden reenviarse al backend Laravel mediante la configuración del frontend. Laravel concentra autenticación, reglas de negocio, persistencia PostgreSQL, almacenamiento de imágenes y las APIs públicas y administrativas. La vitrina externa utiliza endpoints de consulta específicos y el módulo de analítica recibe eventos de navegación con limitación de tasa.')
    add_table(d, ['Origen', 'Responsabilidad', 'Destino'], [
        ['Navegador', 'Catálogo, cuenta, carrito, panel administrativo', 'Next.js'],
        ['Next.js', 'Interfaz y proxy de API o almacenamiento', 'Laravel'],
        ['Laravel', 'Autenticación, reglas, permisos, inventario y órdenes', 'PostgreSQL y almacenamiento'],
        ['Vitrina externa', 'Consulta de piezas seleccionadas', 'API externa de Laravel'],
    ])
    d.add_heading('Capítulo 2 Modelo funcional y de datos', 1)
    d.add_heading('2.1 Entidades principales', 2)
    add_table(d, ['Entidad', 'Relación y propósito'], [
        ['Categoría', 'Agrupa productos por tema; su slug se usa en filtros públicos.'],
        ['Emisión', 'Agrupa piezas por emisión conmemorativa o periodo.'],
        ['Producto', 'Ficha filatélica con código, precio, valor facial, atributos, stock, imágenes y estado comercial.'],
        ['Orden y detalle', 'Pedido del coleccionista y sus piezas, cantidades y subtotales.'],
        ['Envío', 'Guía, destino y estado logístico asociado a una orden.'],
        ['Movimiento de inventario', 'Historial de ingresos, salidas o ajustes de una pieza.'],
        ['Evento de sitio', 'Evento de analítica para página, categoría, pieza, carrito o inicio de compra.'],
    ])
    d.add_heading('2.2 Reglas relevantes', 2)
    add_bullets(d, ['El catálogo muestra piezas incluso si la compra está deshabilitada o el stock es cero; el botón indica su estado.', 'La creación de una orden valida disponibilidad y stock en el backend.', 'No se puede eliminar una categoría con productos asociados.', 'Los filtros del catálogo se obtienen desde la API de categorías, por lo que reflejan altas, cambios y bajas administrativas.', 'La selección de vitrina es independiente de la disponibilidad de compra.'])
    d.add_heading('Capítulo 3 Interfaces y flujos', 1)
    d.add_heading('3.1 API pública', 2)
    add_table(d, ['Ruta', 'Uso'], [
        ['GET /api/products', 'Listado público de piezas con filtros.'],
        ['GET /api/products/{slug}', 'Ficha técnica de una pieza.'],
        ['GET /api/categories y /api/emissions', 'Filtros y agrupaciones del catálogo.'],
        ['POST /api/orders', 'Registro de una orden con validación de disponibilidad.'],
        ['GET /api/tracking/{code}', 'Consulta de seguimiento.'],
        ['GET /api/external/showcase', 'Piezas seleccionadas para la vitrina externa.'],
        ['POST /api/site-events', 'Registro de eventos de analítica.'],
    ])
    d.add_heading('3.2 API administrativa', 2)
    d.add_paragraph('Las rutas con prefijo /api/admin requieren autenticación Sanctum y autorización de módulo. Cubren estadísticas, órdenes, productos, disponibilidad comercial, inventario, despacho, envíos, usuarios, roles, reportes, auditoría, categorías, emisiones, tokens e integración de vitrina.')
    d.add_heading('3.3 Flujo de adquisición', 2)
    add_bullets(d, ['El visitante abre una pieza desde el catálogo o la vitrina externa.', 'El cliente autenticado agrega una pieza disponible al carrito.', 'Al confirmar, el backend valida stock y crea la orden.', 'Almacén verifica, prepara y actualiza los estados de despacho.', 'El envío incorpora guía y estados hasta la entrega.'])
    d.add_heading('Capítulo 4 Seguridad y operación', 1)
    d.add_heading('4.1 Seguridad', 2)
    add_bullets(d, ['Autenticación con Laravel Sanctum y rutas administrativas protegidas.', 'Roles oficiales: SUPER_ADMIN, ADMIN_PRODUCTOS_ALMACEN y CLIENTE.', 'Validación de carga de imágenes y uso de almacenamiento público enlazado.', 'Auditoría de acciones administrativas y registro de eventos de sitio con limitación de tasa.', 'Las credenciales iniciales deben cambiarse después de la instalación.'])
    d.add_heading('4.2 Despliegue y actualización', 2)
    d.add_paragraph('En una instalación existente se debe realizar respaldo de PostgreSQL y del almacenamiento público antes de publicar código. No se deben usar comandos que reinicialicen la base de datos. La guía de actualización del repositorio indica la secuencia de migraciones, inicialización de catálogo, actualización controlada de precios, enlace de almacenamiento, cachés y compilación del frontend.')
    add_table(d, ['Componente', 'Verificación operativa'], [
        ['Backend', 'Dependencias instaladas, migraciones aplicadas, cachés regeneradas y permisos de escritura en storage.'],
        ['Base de datos', 'Respaldo validado, PostgreSQL disponible y precios revisados antes de aplicar cambios.'],
        ['Frontend', 'Variables de origen correctas, compilación satisfactoria y proceso Next.js reiniciado.'],
        ['Archivos', 'Enlace public/storage activo y copias de imágenes persistentes entre publicaciones.'],
    ])
    d.add_heading('Capítulo 5 Mantenimiento y pruebas', 1)
    add_bullets(d, ['Mantener migraciones versionadas y evitar cambios manuales no documentados en producción.', 'Ejecutar pruebas del backend y frontend antes de publicar cambios.', 'Comprobar catálogo, ficha, carrito, permisos de roles, inventario, despacho, vitrina y métricas después de cada actualización.', 'Revisar los registros de auditoría y la salud del sistema ante incidencias.', 'Usar el seeder y los comandos de precios siguiendo la guía de producción para no reemplazar usuarios, pedidos o existencias existentes.'])
    d.add_heading('Anexo Operación de cuentas iniciales', 1)
    d.add_paragraph('El seeder crea cuentas iniciales solo cuando no existen: administrador, almacén y cliente. Si una cuenta ya existe, se conservan sus credenciales y sus roles. Por seguridad, las contraseñas predeterminadas no se incluyen en este documento técnico; deben administrarse mediante el procedimiento institucional de acceso.')
    return d

if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    docs = [
        ('Manual de Usuario Filatelia Bolivia.docx', manual()),
        ('Documento de Investigacion Filatelia Bolivia.docx', investigation()),
        ('Documento Tecnico Filatelia Bolivia.docx', technical()),
    ]
    for name, document in docs:
        document.core_properties.title = name.replace('.docx','')
        document.core_properties.author = 'Correos de Bolivia'
        document.save(OUT / name)
        print(OUT / name)
