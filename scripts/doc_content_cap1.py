import os
from doc_common import (
    add_h1, add_h2, add_h3, add_p, add_bullet, add_callout, 
    add_table_custom, add_figure_image, DIAGRAMS_DIR
)

def render_capitulo_1(doc):
    add_h1(doc, "CAPÍTULO 1 — DESCRIPCIÓN GENERAL DEL SISTEMA")
    
    # 1.1 Descripción del sistema
    add_h2(doc, "1.1 Descripción del sistema")
    add_p(doc, 
        "La plataforma Filatelia Bolivia (denominada técnicamente en su segunda generación como Filatelia2) "
        "es un ecosistema web integral de misión crítica concebido y desarrollado bajo la tutela institucional "
        "de la Agencia Boliviana de Correos (AGBC). Su propósito primordial consiste en modernizar, digitalizar, "
        "custodiar, autenticar y comercializar el patrimonio filatélico y numismático del Estado Plurinacional "
        "de Bolivia, transformando un archivo histórico tradicionalmente disperso en una infraestructura "
        "digital transaccional, interactiva y soberana de alcance nacional e internacional.")
    
    add_p(doc, "Qué hace el sistema: La plataforma orquesta de manera unificada y desacoplada los siguientes procesos medulares:")
    add_bullet(doc, "Ofrece un entorno inmersivo para la exploración de sellos postales, hojas bloque, sobres de primer día (FDC) y emisiones conmemorativas, con filtros facetados por categoría temática, periodo histórico y año.", bold_prefix="• Catálogo digital de alta fidelidad: ")
    add_bullet(doc, "Implementa una tecnología avanzada en cliente basada en HTML5 Canvas que permite a peritos, evaluadores y coleccionistas examinar con aumentos de hasta 10x los microdetalles de calcografía, dentado, filigrana y estado de la goma original, simulando un microscopio filatélico digital.", bold_prefix="• Peritaje microscópico interactivo (Lupa 10x): ")
    add_bullet(doc, "Provee a los coleccionistas una canasta de compras segura con validación atómica de existencias, cálculo automatizado de tarifas postales y emisión de órdenes de compra protegidas contra concurrencia.", bold_prefix="• Adquisición y comercialización de piezas: ")
    add_bullet(doc, "Mapea con exactitud milimétrica la ubicación física de cada lote y pieza dentro de la bóveda de seguridad central de Correos de Bolivia (Sala, Armario, Gaveta, Álbum y Sobre numerado).", bold_prefix="• Gestión topográfica física en bóveda: ")
    add_bullet(doc, "Controla y audita el procedimiento obligatorio de preservación que exige ensobretar cada pieza numismática en papel glassine neutro libre de ácido antes de su entrega a la valija postal de distribución.", bold_prefix="• Mesa de despacho y empaque en papel glassine: ")
    add_bullet(doc, "Expone endpoints RESTful protegidos por tokens de acceso personal encriptados (AES-256-CBC) para abastecer a vitrinas satélites como Correos Market y sistemas de museografía nacional.", bold_prefix="• Interoperabilidad y vitrina postal satélite: ")
    add_bullet(doc, "Registra de forma inmutable cada modificación en la tasación de catálogo y facial de las piezas, respaldando técnicamente la plusvalía patrimonial del Estado boliviano.", bold_prefix="• Bitácora de revalorizaciones y auditoría: ")
    add_bullet(doc, "Integra un motor de analítica web nativo en cliente (site-activity.js) que mide el embudo de conversión y demanda filatélica respetando estrictamente cabeceras de privacidad (DNT y GPC) y anonimizando identificadores con la clave criptográfica del servidor.", bold_prefix="• Telemetría de negocio Zero-PII: ")

    add_p(doc, 
        "Qué problema resuelve: Históricamente, la custodia y venta de sellos postales en Bolivia dependía de libros "
        "contables físicos, planillas de cálculo no sincronizadas y ventas de mostrador restringidas a la oficina central "
        "de La Paz. Esta desarticulación provocaba graves riesgos: pérdida de ejemplares por falta de ubicación atómica "
        "en bóveda, deterioro de la goma original por manipulación sin empaque glassine protector, inaccesibilidad para "
        "coleccionistas del interior y exterior del país, y falta de justificación técnica documental ante aumentos del "
        "valor de mercado de emisiones clásicas. Filatelia2 resuelve integralmente esta brecha mediante un modelo "
        "transaccional blindado, trazable y visualmente riguroso.")

    add_p(doc, 
        "Alcance institucional y usuarios objetivo: El ecosistema opera bajo dos grandes frentes operacionales: "
        "el Portal del Coleccionista (público general, filatelistas e investigadores) y la Suite Administrativa Institucional, "
        "restringida mediante control de acceso basado en roles (RBAC) para el Administrador Filatélico, el Encargado "
        "de Bóveda (Almacén), el Operador de Despacho y el Super Administrador de Sistemas de la AGBC.")

    # 1.2 Stack tecnológico
    add_h2(doc, "1.2 Stack tecnológico")
    add_p(doc, 
        "El ecosistema Filatelia Bolivia fue diseñado sobre un stack tecnológico moderno, robusto y de alto "
        "rendimiento que articula un frontend reactivo con renderizado híbrido y un backend transaccional con "
        "garantías ACID. A continuación, se detallan los componentes, herramientas y librerías declaradas en "
        "los entornos de desarrollo y producción:")

    # Table: Frontend Stack
    headers_fe = ["Capa / Componente", "Tecnología Seleccionada", "Versión", "Propósito en Filatelia2"]
    rows_fe = [
        ["Framework de Aplicación", "Next.js (App Router)", "16.3.5", "Renderizado híbrido (SSR/CSR), enrutamiento dinámico y proxy inverso"],
        ["Librería de Interfaz", "React", "19.2.8", "Construcción declarativa de componentes de cliente y servidor"],
        ["Lenguaje de Programación", "TypeScript", "5.x", "Tipado estático estricto, interfaces de dominio y prevención de errores"],
        ["Motor de Estilos CSS", "Tailwind CSS", "4.0.0", "Diseño responsivo utility-first optimizado para alta densidad de información"],
        ["Iconografía Vectorial", "Lucide React", "0.453.0", "Símbolos semánticos para navegación, estados postales y controles"],
        ["Visor de Peritaje 10x", "HTML5 Canvas API Nativo", "Nativo W3C", "Ampliación macroscópica de texturas, filigranas y calcografía sin recompresión"],
        ["Cliente HTTP / Telemetría", "Fetch API & site-activity.js", "Nativo / ES2024", "Peticiones asíncronas hacia API Laravel y telemetría anonimizada Zero-PII"]
    ]
    add_table_custom(doc, "Stack tecnológico del Frontend (Cliente y Servidor Web)", headers_fe, rows_fe, [1.5, 1.4, 0.8, 2.8], table_num=1)

    # Table: Backend Stack
    headers_be = ["Capa / Componente", "Tecnología Seleccionada", "Versión", "Propósito en Filatelia2"]
    rows_be = [
        ["Framework Web Central", "Laravel Framework", "12.0", "Lógica de negocio, enrutamiento RESTful, transacciones y middleware"],
        ["Lenguaje Backend", "PHP", "8.2+ / 8.3", "Ejecución tipada de alto desempeño bajo entorno PHP-FPM"],
        ["Autenticación & API Security", "Laravel Sanctum", "4.0", "Emisión de tokens personales Bearer y autenticación stateful por cookies"],
        ["Control de Acceso (RBAC)", "Spatie Laravel-Permission", "6.9", "Matriz granular de roles institucionales y permisos sobre rutas y acciones"],
        ["Base de Datos Principal", "PostgreSQL / SQLite", "16.2 / 3.45", "Persistencia relacional con integridad referencial y transacciones ACID"],
        ["Monitoreo y Rendimiento", "Laravel Pulse", "1.2", "Telemetría de consultas lentas, consumo de memoria y concurrencia de endpoints"],
        ["Cifrado y Hashing", "OpenSSL & Argon2id", "FIPS / Libsodium", "Cifrado AES-256-CBC de tokens satélite y hash seguro de contraseñas"]
    ]
    add_table_custom(doc, "Stack tecnológico del Backend y Base de Datos", headers_be, rows_be, [1.5, 1.4, 0.8, 2.8], table_num=2)

    add_callout(doc, "Justificación de la Selección del Stack",
        "La separación entre Next.js 16 y Laravel 12 obedece a un patrón arquitectónico desacoplado (Headless Architecture). "
        "Esta decisión permite entregar al coleccionista una experiencia de usuario instantánea y fluida con soporte de SEO "
        "para el catálogo público, al tiempo que delega la seguridad perimetral, la custodia transaccional del stock en bóveda "
        "y el cifrado de contratos de interoperabilidad en la solidez empresarial de Laravel y PostgreSQL.")

    # 1.3 Arquitectura general del sistema
    add_h2(doc, "1.3 Arquitectura general del sistema")
    
    add_h3(doc, "1.3.1 Enfoque arquitectónico")
    add_p(doc, 
        "El sistema adopta una arquitectura desacoplada orientada a servicios (API-First / Headless), estructurada en cuatro "
        "capas bien diferenciadas: Capa de Presentación, Capa de Enrutamiento y Proxy, Capa de Lógica de Negocio y Dominio, "
        "y Capa de Persistencia y Almacenamiento. El navegador interactúa con el frontend Next.js, el cual resuelve el renderizado "
        "inicial de páginas públicas mediante Server-Side Rendering (SSR) y reenvía las solicitudes de datos privados o mutaciones "
        "hacia el backend Laravel mediante el prefijo '/api'. Esta disposición neutraliza riesgos de exposición directa de "
        "credenciales del motor de base de datos y optimiza los flujos de almacenamiento en caché.")

    add_h3(doc, "1.3.2 Capas del sistema")
    add_p(doc, "A continuación, se describen las responsabilidades técnicas de cada capa:")
    add_bullet(doc, "Aloja la interfaz gráfica reactiva para coleccionistas y operadores administrativos. Implementa componentes interactivos como el visor macroscópico de peritaje en Canvas 10x, el carrito reactivo y la mesa de despacho.", bold_prefix="1. Capa de Presentación (Frontend Client): ")
    add_bullet(doc, "Next.js actúa como pasarela intermedia, gestionando el enrutamiento de páginas, el pre-renderizado de fichas filatélicas para motores de búsqueda, la entrega de recursos estáticos y el redireccionamiento transparente de peticiones hacia el backend.", bold_prefix="2. Capa de Enrutamiento y Proxy (Next.js Node Server): ")
    add_bullet(doc, "El núcleo Laravel ejecuta las reglas de negocio, valida autorizaciones mediante el middleware Sanctum y el esquema RBAC de Spatie, administra la cola de despacho y orquesta las transacciones de compra e inventario.", bold_prefix="3. Capa de Negocio y Controladores (Laravel 12 API): ")
    add_bullet(doc, "Garantiza la persistencia física y atómica de la información mediante PostgreSQL 16 (con soporte de claves foráneas ON DELETE RESTRICT e índices B-Tree) y el sistema de archivos local seguro (storage/app/public) para las imágenes maestras de piezas postales.", bold_prefix="4. Capa de Persistencia y Medios (PostgreSQL & Storage): ")

    # Figure 1: Diagrama de Arquitectura
    arch_img = os.path.join(DIAGRAMS_DIR, "diagrama_arquitectura.png")
    add_figure_image(doc, arch_img, "Diagrama de Arquitectura General en Capas del Ecosistema Filatelia Bolivia", fig_num=1, width_inch=6.0)

print("doc_content_cap1 ready.")
