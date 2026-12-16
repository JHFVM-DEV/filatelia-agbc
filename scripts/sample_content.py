import pypdf

reader = pypdf.PdfReader("docs/intranet3_ref.pdf")

pages_to_sample = [
    (8, "1.1 Descripcion del sistema"),
    (10, "1.2 Stack tecnologico"),
    (13, "1.3 Arquitectura general"),
    (16, "2.1 Descripcion contexto y necesidad"),
    (17, "2.2 Requerimientos instalacion y entorno"),
    (18, "2.3 Requerimientos funcionales"),
    (20, "2.4 Requerimientos no funcionales"),
    (22, "2.5 Historias de usuario"),
    (30, "2.6 Cronograma"),
    (32, "3.1 Estructura del proyecto"),
    (60, "4.1 Variables de entorno"),
    (61, "4.2 Instalacion paso a paso"),
    (62, "4.3 Modulos del sistema"),
    (65, "4.4 Rutas y endpoints"),
    (69, "4.5 Base de datos DDL"),
    (80, "4.6 Credenciales"),
    (84, "5.1 Plan de pruebas"),
    (86, "5.2 Pruebas funcionales"),
    (87, "5.3 Pruebas integracion"),
    (88, "5.4 Errores comunes"),
    (90, "5.5 Seguridad del sistema"),
    (91, "Conclusiones"),
    (92, "Recomendaciones"),
    (93, "Bibliografia")
]

for p_num, label in pages_to_sample:
    print(f"\n==================== {label} (Page {p_num}) ====================")
    text = reader.pages[p_num - 1].extract_text()
    print(text[:1200])
