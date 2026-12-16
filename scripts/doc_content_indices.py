from doc_common import (
    add_h1, add_h2, add_p, COLOR_PRIMARY, COLOR_SECONDARY, COLOR_TEXT, COLOR_MUTED
)
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def render_indices(doc):
    # ================= ÍNDICE GENERAL =================
    add_h1(doc, "ÍNDICE GENERAL")
    
    sections = [
        ("CAPÍTULO 1 — DESCRIPCIÓN GENERAL DEL SISTEMA", "1", True),
        ("1.1 Descripción del sistema", "2", False),
        ("1.2 Stack tecnológico", "4", False),
        ("1.3 Arquitectura general del sistema", "6", False),
        ("    1.3.1 Enfoque arquitectónico", "6", False),
        ("    1.3.2 Capas del sistema", "7", False),
        ("CAPÍTULO 2 — ANÁLISIS DE REQUISITOS", "8", True),
        ("2.1 Descripción del contexto y necesidad", "9", False),
        ("2.2 Requerimientos de instalación y entorno", "10", False),
        ("2.3 Requerimientos funcionales", "11", False),
        ("2.4 Requerimientos no funcionales", "13", False),
        ("2.5 Historias de usuario", "15", False),
        ("2.6 Cronograma de desarrollo", "22", False),
        ("CAPÍTULO 3 — DISEÑO DEL SISTEMA", "23", True),
        ("3.1 Estructura del proyecto", "24", False),
        ("3.2 Diagramas de casos de uso", "26", False),
        ("3.3 Diagrama de clases", "30", False),
        ("3.4 Modelo entidad-relación", "31", False),
        ("3.5 Diagramas de estados", "32", False),
        ("3.6 Diagramas de secuencia", "34", False),
        ("3.7 Diagrama de despliegue", "38", False),
        ("3.8 Mapa navegacional", "39", False),
        ("CAPÍTULO 4 — DESARROLLO E IMPLEMENTACIÓN", "40", True),
        ("4.1 Configuración del entorno y variables de entorno", "41", False),
        ("4.2 Instalación paso a paso", "43", False),
        ("4.3 Descripción de módulos del sistema", "44", False),
        ("4.4 Documentación de rutas y endpoints", "68", False),
        ("4.5 Base de datos: scripts y estructura", "71", False),
        ("4.6 Credenciales de prueba por rol", "75", False),
        ("4.7 Flujograma del proceso principal", "76", False),
        ("CAPÍTULO 5 — PRUEBAS Y CALIDAD", "78", True),
        ("5.1 Plan de pruebas", "79", False),
        ("5.2 Pruebas funcionales (caja negra)", "80", False),
        ("5.3 Pruebas de integración", "83", False),
        ("5.4 Errores comunes y soluciones", "84", False),
        ("5.5 Seguridad del sistema", "86", False),
        ("CONCLUSIONES", "88", True),
        ("RECOMENDACIONES", "89", True),
        ("BIBLIOGRAFÍA", "90", True)
    ]
    
    for title, pg, is_main in sections:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4 if is_main else 1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.1
        
        r_title = p.add_run(title)
        r_title.font.name = 'Calibri'
        r_title.font.size = Pt(10 if is_main else 9.5)
        r_title.bold = is_main
        r_title.font.color.rgb = COLOR_PRIMARY if is_main else COLOR_TEXT
        
        # Leader dots
        dots_count = max(2, 70 - len(title))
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

    # ================= ÍNDICE DE TABLAS =================
    add_h1(doc, "ÍNDICE DE TABLAS")
    tables_list = [
        ("Tabla 1: Stack tecnológico del Frontend (Cliente y Servidor Web)", "4"),
        ("Tabla 2: Stack tecnológico del Backend y Base de Datos", "5"),
        ("Tabla 3: Requerimientos de hardware mínimos y recomendados", "10"),
        ("Tabla 4: Requerimientos de software y entorno de ejecución", "10"),
        ("Tabla 5: Catálogo consolidado de Requerimientos Funcionales (RF)", "11"),
        ("Tabla 6: Catálogo consolidado de Requerimientos No Funcionales (RNF)", "13"),
        ("Tabla 7: Historia de Usuario HU-01 — Registro e Inicio de Sesión", "15"),
        ("Tabla 8: Historia de Usuario HU-02 — Exploración del Catálogo Filatélico", "15"),
        ("Tabla 9: Historia de Usuario HU-03 — Peritaje Macroscópico con Lupa 10x", "16"),
        ("Tabla 10: Historia de Usuario HU-04 — Adquisición de Piezas y Pedido", "16"),
        ("Tabla 11: Historia de Usuario HU-05 — Seguimiento Postal en Tiempo Real", "17"),
        ("Tabla 12: Historia de Usuario HU-06 — Panel de Control y KPIs", "17"),
        ("Tabla 13: Historia de Usuario HU-07 — Curaduría y Catálogo Maestro", "18"),
        ("Tabla 14: Historia de Usuario HU-08 — Control de Disponibilidad Comercial", "18"),
        ("Tabla 15: Historia de Usuario HU-09 — Asignación Topográfica en Bóveda", "19"),
        ("Tabla 16: Historia de Usuario HU-10 — Mesa de Despacho y Papel Glassine", "19"),
        ("Tabla 17: Historia de Usuario HU-11 — Despacho y Valijas Postales", "20"),
        ("Tabla 18: Historia de Usuario HU-12 — Revalorización de Piezas y Plusvalía", "20"),
        ("Tabla 19: Historia de Usuario HU-13 — Emisión de Tokens de API Satélite", "21"),
        ("Tabla 20: Historia de Usuario HU-14 — Roles y Permisos RBAC", "21"),
        ("Tabla 21: Cronograma y fases de desarrollo del proyecto", "22"),
        ("Tabla 22: Variables de entorno requeridas en el Backend (Laravel 12)", "41"),
        ("Tabla 23: Variables de entorno requeridas en el Frontend (Next.js 16)", "42"),
        ("Tabla 24: Catálogo oficial de endpoints RESTful de la plataforma", "68"),
        ("Tabla 25: Cuentas institucionales para pruebas de homologación QA", "75"),
        ("Tabla 26: Matriz de Pruebas Funcionales de Caja Negra (CP-01 a CP-25)", "80"),
        ("Tabla 27: Matriz de Errores Comunes, Diagnóstico y Soluciones Técnicas", "84")
    ]

    for title, pg in tables_list:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.1
        
        r_title = p.add_run(title)
        r_title.font.name = 'Calibri'
        r_title.font.size = Pt(9.5)
        r_title.font.color.rgb = COLOR_TEXT
        
        dots_count = max(2, 75 - len(title))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Calibri'
        r_dots.font.size = Pt(8.5)
        r_dots.font.color.rgb = COLOR_MUTED
        
        r_pg = p.add_run(pg)
        r_pg.font.name = 'Calibri'
        r_pg.font.size = Pt(9.5)
        r_pg.bold = True
        r_pg.font.color.rgb = COLOR_PRIMARY

    doc.add_page_break()

    # ================= ÍNDICE DE FIGURAS =================
    add_h1(doc, "ÍNDICE DE FIGURAS")
    figures_list = [
        ("Figura 1: Diagrama de Arquitectura General en Capas del Sistema", "7"),
        ("Figura 2: Diagrama de Gantt del Cronograma de Desarrollo", "23"),
        ("Figura 3: Diagrama de Casos de Uso — Autenticación y Control RBAC", "26"),
        ("Figura 4: Diagrama de Casos de Uso — Catálogo, Peritaje 10x y Pedidos", "27"),
        ("Figura 5: Diagrama de Casos de Uso — Bóveda Física y Mesa Glassine", "28"),
        ("Figura 6: Diagrama de Casos de Uso — Vitrina Satélite y Auditoría", "29"),
        ("Figura 7: Diagrama de Clases del Dominio Filatélico y Comercial", "30"),
        ("Figura 8: Modelo Entidad-Relación (MER) Relacional", "31"),
        ("Figura 9: Diagrama de Estados — Ciclo de Vida de Pedidos y Sellos", "33"),
        ("Figura 10: Diagrama de Estados — Custodia en Bóveda y Mesa Glassine", "34"),
        ("Figura 11: Diagrama de Secuencia — Autenticación y Emisión Sanctum", "35"),
        ("Figura 12: Diagrama de Secuencia — Peritaje 10x y Checkout Transaccional", "36"),
        ("Figura 13: Diagrama de Secuencia — Mesa de Despacho y Empaque Glassine", "37"),
        ("Figura 14: Diagrama de Secuencia — Consumo Satélite por Correos Market", "38"),
        ("Figura 15: Diagrama de Despliegue de la Infraestructura en Servidor AGBC", "39"),
        ("Figura 16: Mapa Navegacional Completo del Ecosistema Filatelia Bolivia", "40"),
        ("Figura 17: Interfaz de usuario — Módulo 1: Portada Institucional", "44"),
        ("Figura 18: Interfaz de usuario — Módulo 2: Catálogo Filatélico y Filtros", "45"),
        ("Figura 19: Interfaz de usuario — Módulo 3: Ficha Técnica y Visor Lupa 10x", "46"),
        ("Figura 20: Interfaz de usuario — Módulo 4: Historia Postal y Patrimonio", "47"),
        ("Figura 21: Interfaz de usuario — Módulo 5: Certificación y Autenticidad", "48"),
        ("Figura 22: Interfaz de usuario — Módulo 6: Registro y Acceso de Usuarios", "49"),
        ("Figura 23: Interfaz de usuario — Módulo 7: Dashboard Ejecutivo", "50"),
        ("Figura 24: Interfaz de usuario — Módulo 8: Gestión de Pedidos y Cobranza", "51"),
        ("Figura 25: Interfaz de usuario — Módulo 9: Curaduría de Piezas Postales", "52"),
        ("Figura 26: Interfaz de usuario — Módulo 10: Disponibilidad Comercial", "53"),
        ("Figura 27: Interfaz de usuario — Módulo 11: Categorías Temáticas", "54"),
        ("Figura 28: Interfaz de usuario — Módulo 12: Emisiones Conmemorativas", "55"),
        ("Figura 29: Interfaz de usuario — Módulo 13: Inventario y Topografía Bóveda", "56"),
        ("Figura 30: Interfaz de usuario — Módulo 14: Mesa de Despacho Glassine", "57"),
        ("Figura 31: Interfaz de usuario — Módulo 15: Logística Postal y Valijas", "58"),
        ("Figura 32: Interfaz de usuario — Módulo 16: Visor de Logs del Servidor", "59"),
        ("Figura 33: Interfaz de usuario — Módulo 17: Telemetría Web y Embudo Zero-PII", "60"),
        ("Figura 34: Interfaz de usuario — Módulo 18: Vitrina Postal Satélite", "61"),
        ("Figura 35: Interfaz de usuario — Módulo 19: Gestión de Tokens de API", "62"),
        ("Figura 36: Interfaz de usuario — Módulo 20: Administración de Usuarios", "63"),
        ("Figura 37: Interfaz de usuario — Módulo 21: Matriz de Roles y Permisos RBAC", "64"),
        ("Figura 38: Interfaz de usuario — Módulo 22: Monitoreo de Salud Pulse", "65"),
        ("Figura 39: Interfaz de usuario — Módulo 23: Fichas Técnicas de Almacén", "66"),
        ("Figura 40: Flujograma del Proceso Filatélico Integral", "77")
    ]

    for title, pg in figures_list:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.1
        
        r_title = p.add_run(title)
        r_title.font.name = 'Calibri'
        r_title.font.size = Pt(9.5)
        r_title.font.color.rgb = COLOR_TEXT
        
        dots_count = max(2, 75 - len(title))
        r_dots = p.add_run(" " + "." * dots_count + " ")
        r_dots.font.name = 'Calibri'
        r_dots.font.size = Pt(8.5)
        r_dots.font.color.rgb = COLOR_MUTED
        
        r_pg = p.add_run(pg)
        r_pg.font.name = 'Calibri'
        r_pg.font.size = Pt(9.5)
        r_pg.bold = True
        r_pg.font.color.rgb = COLOR_PRIMARY

    doc.add_page_break()

print("doc_content_indices ready.")
