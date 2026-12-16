import os
from doc_common import (
    add_h1, add_h2, add_h3, add_p, add_bullet, add_callout, add_code_block,
    add_table_custom, add_figure_image, DIAGRAMS_DIR
)

def render_capitulo_3(doc):
    add_h1(doc, "CAPÍTULO 3 — DISEÑO DEL SISTEMA")
    
    # 3.1 Estructura del proyecto
    add_h2(doc, "3.1 Estructura del proyecto")
    add_p(doc, 
        "La base de código del ecosistema Filatelia Bolivia se organiza bajo una estructura desacoplada y modular. "
        "A continuación, se detalla la jerarquía de directorios y la responsabilidad de los componentes centrales "
        "tanto del frontend (Next.js) como del backend (Laravel):")

    add_p(doc, "Estructura de Directorios del Frontend (Next.js 16 / TypeScript):", bold_prefix="Frontend: ")
    fe_tree = (
        "frontend/\n"
        "├── public/                      # Recursos estáticos servidos directamente por el servidor web\n"
        "│   ├── images/                  # Logotipos institucionales (FILATELIA-1.png, AGBC)\n"
        "│   └── stamps/                  # Imágenes base y miniaturas de estampillas\n"
        "├── src/\n"
        "│   ├── app/                     # Enrutamiento App Router de Next.js (páginas y layouts)\n"
        "│   │   ├── admin/               # Suite administrativa institucional (RBAC protegido)\n"
        "│   │   │   ├── api-keys/        # Gestión de tokens de API y contratos de integración\n"
        "│   │   │   ├── categorias/      # Curaduría de categorías temáticas filatélicas\n"
        "│   │   │   ├── despacho/        # Logística de envíos y consolidación de valijas postales\n"
        "│   │   │   ├── disponibilidad/  # Control de venta y cupos de compra por pieza\n"
        "│   │   │   ├── emisiones/       # Registro de emisiones conmemorativas y decretos\n"
        "│   │   │   ├── inventario/      # Bóveda física y asignación topográfica de piezas\n"
        "│   │   │   ├── logs/            # Visor en tiempo real de excepciones del servidor\n"
        "│   │   │   ├── mesa-despacho/   # Mesa de empaque protector en papel glassine\n"
        "│   │   │   ├── metricas/        # Panel de telemetría y embudo de conversión Zero-PII\n"
        "│   │   │   ├── pedidos/         # Gestión integral de órdenes y validación de pagos\n"
        "│   │   │   ├── piezas/          # Alta y edición del catálogo maestro de sellos\n"
        "│   │   │   ├── pulse/           # Monitoreo de salud y rendimiento de Laravel Pulse\n"
        "│   │   │   ├── roles-permisos/  # Matriz de privilegios RBAC de Spatie\n"
        "│   │   │   ├── users/           # Administración de cuentas y operadores\n"
        "│   │   │   └── vitrina/         # Curaduría de vitrina postal satélite\n"
        "│   │   ├── catalogo/            # Catálogo público con filtros y búsqueda facetada\n"
        "│   │   │   └── [slug]/          # Ficha técnica individual y peritaje con lupa 10x\n"
        "│   │   ├── certificacion/       # Guía de autenticidad, grados filatélicos y normas\n"
        "│   │   ├── historia/            # Historia postal, acervo y patrimonio numismático\n"
        "│   │   ├── login/ & registro/   # Flujos de autenticación estándar y Google OAuth\n"
        "│   │   ├── perfil/              # Panel de coleccionista e historial de compras\n"
        "│   │   └── seguimiento/         # Rastreo postal público por código de tracking\n"
        "│   ├── components/              # Componentes de interfaz reactivos reutilizables\n"
        "│   │   ├── PeritajeViewer.tsx   # Visor macroscópico 10x en Canvas (anverso/reverso)\n"
        "│   │   ├── CartDrawer.tsx       # Carrito lateral reactivo con validación de stock\n"
        "│   │   ├── GoogleSignInButton.tsx # Botón federado de autenticación con Google\n"
        "│   │   └── Navbar.tsx & Footer.tsx # Navegación principal institucional\n"
        "│   └── lib/                     # Utilidades, cliente API y tipos TypeScript de dominio\n"
        "├── package.json                 # Declaración de dependencias (Next 16, React 19, Tailwind)\n"
        "└── tsconfig.json                # Configuración de compilación TypeScript estricta"
    )
    add_code_block(doc, fe_tree)

    add_p(doc, "Estructura de Directorios del Backend (Laravel 12 / PHP 8.2+):", bold_prefix="Backend: ")
    be_tree = (
        "backend/\n"
        "├── app/\n"
        "│   ├── Http/Controllers/Api/    # Controladores de la API RESTful institucional\n"
        "│   │   ├── AdminController.php  # Bóveda, pedidos, piezas, despacho y reportes\n"
        "│   │   ├── AnalyticsController.php # Telemetría Zero-PII y cálculo de métricas\n"
        "│   │   ├── ApiController.php    # Catálogo público, carrito, checkout y perfiles\n"
        "│   │   ├── ApiTokenController.php # Tokens encriptados, OpenAPI, Postman y Word\n"
        "│   │   ├── ExternalIntegrationController.php # Endpoints para vitrina satélite\n"
        "│   │   └── ShowcaseController.php # Gestión de piezas en vitrina satélite\n"
        "│   ├── Models/                  # Modelos Eloquent con relaciones y casts de negocio\n"
        "│   │   ├── Product.php          # Pieza filatélica, valor facial, precio y bóveda\n"
        "│   │   ├── Category.php         # Categorías temáticas oficiales\n"
        "│   │   ├── Emission.php         # Emisiones conmemorativas y decretos supremos\n"
        "│   │   ├── Order.php & OrderItem.php # Órdenes de compra y detalle de items\n"
        "│   │   ├── Shipment.php         # Registro logístico de valijas y despachos\n"
        "│   │   ├── AuditLog.php         # Bitácora inmutable de eventos sensibles\n"
        "│   │   ├── Revaluation.php      # Historial de plusvalía y justificación técnica\n"
        "│   │   └── SiteAnalytic.php     # Registro de eventos de navegación anonimizados\n"
        "├── database/\n"
        "│   ├── migrations/              # Esquema DDL versionado de base de datos relacional\n"
        "│   └── seeders/                 # Semilleros de catálogo oficial y cuentas iniciales\n"
        "├── routes/\n"
        "│   └── api.php                  # Catálogo de rutas REST públicas y protegidas con Sanctum\n"
        "└── composer.json                # Dependencias PHP (Laravel 12, Sanctum 4, Spatie RBAC)"
    )
    add_code_block(doc, be_tree)

    # 3.2 Diagramas de casos de uso
    add_h2(doc, "3.2 Diagramas de casos de uso")
    add_p(doc, 
        "Los diagramas de casos de uso modelan las interacciones formales entre los diferentes actores (humanos y sistemas) "
        "y los límites de servicio de la plataforma Filatelia Bolivia. Se han estructurado cuatro diagramas especializados "
        "por subsistemas funcionales:")

    add_p(doc, "Actores del Sistema:")
    add_bullet(doc, "Usuario público que navega el catálogo, realiza peritaje visual de piezas, gestiona su canasta de compras, genera pedidos y efectúa el seguimiento postal de sus envíos.", bold_prefix="• Coleccionista / Cliente: ")
    add_bullet(doc, "Responsable de la curaduría del acervo numismático, alta y edición de estampillas, control de disponibilidad comercial de compra, fijación de revalorizaciones y gestión de emisiones.", bold_prefix="• Administrador Filatélico: ")
    add_bullet(doc, "Encargado de la custodia física dentro de la bóveda de seguridad, asignación de coordenadas topográficas (armario, gaveta, álbum, sobre) y auditoría de existencias atómicas.", bold_prefix="• Encargado de Bóveda (Almacén): ")
    add_bullet(doc, "Operador logístico asignado a la Mesa de Despacho, responsable de extraer las piezas, verificar su estado, aplicar el empaque protector obligatorio en papel glassine y generar valijas.", bold_prefix="• Operador de Despacho: ")
    add_bullet(doc, "Máxima autoridad técnica con acceso irrestricto a la gestión de usuarios, asignación de roles RBAC, emisión de tokens de API satélite, auditoría forense y monitoreo de salud del servidor.", bold_prefix="• Super Administrador: ")
    add_bullet(doc, "Plataformas satélites autorizadas (ej. Correos Market) que consumen el catálogo mediante tokens de acceso personal encriptados.", bold_prefix="• Sistema Satélite Externo: ")

    # Figure 3: CU Autenticación
    cu_auth = os.path.join(DIAGRAMS_DIR, "cu_autenticacion_usuarios.png")
    add_figure_image(doc, cu_auth, "Diagrama de Casos de Uso — Autenticación y Control de Accesos Basado en Roles (RBAC)", fig_num=3, width_inch=5.8)

    # Figure 4: CU Catálogo
    cu_cat = os.path.join(DIAGRAMS_DIR, "cu_catalogo_pedidos.png")
    add_figure_image(doc, cu_cat, "Diagrama de Casos de Uso — Catálogo Público, Peritaje 10x y Gestión de Pedidos", fig_num=4, width_inch=5.8)

    # Figure 5: CU Bóveda
    cu_bov = os.path.join(DIAGRAMS_DIR, "cu_boveda_despacho.png")
    add_figure_image(doc, cu_bov, "Diagrama de Casos de Uso — Custodia Física en Bóveda y Mesa de Despacho Glassine", fig_num=5, width_inch=5.8)

    # Figure 6: CU Vitrina
    cu_vit = os.path.join(DIAGRAMS_DIR, "cu_vitrina_auditoria.png")
    add_figure_image(doc, cu_vit, "Diagrama de Casos de Uso — Vitrina Satélite, Tokens de API y Auditoría Forense", fig_num=6, width_inch=5.8)

    # 3.3 Diagrama de clases
    add_h2(doc, "3.3 Diagrama de clases")
    add_p(doc, 
        "El modelo conceptual de clases del dominio filatélico representa las entidades de negocio, sus atributos "
        "tipados, métodos de operación y las relaciones estructurales que gobiernan la lógica de Filatelia2. "
        "Destaca el desacoplamiento de la entidad Product respecto a sus coordenadas físicas en Bóveda y su historial "
        "de Revalorización:")

    # Figure 7: Clases
    clases_img = os.path.join(DIAGRAMS_DIR, "diagrama_clases.png")
    add_figure_image(doc, clases_img, "Diagrama de Clases del Dominio Filatélico y Comercial de Filatelia Bolivia", fig_num=7, width_inch=6.0)

    # 3.4 Modelo entidad-relación
    add_h2(doc, "3.4 Modelo entidad-relación")
    add_p(doc, 
        "La base de datos relacional (PostgreSQL 16) se modeló en Tercera Forma Normal (3FN), garantizando la integridad "
        "referencial mediante restricciones de clave foránea con borrado restringido (ON DELETE RESTRICT) en entidades "
        "transaccionales para impedir inconsistencias de acervo. A continuación se describe el esquema relacional:")

    # Figure 8: MER
    mer_img = os.path.join(DIAGRAMS_DIR, "modelo_entidad_relacion.png")
    add_figure_image(doc, mer_img, "Modelo Entidad-Relación (MER) Relacional del Ecosistema Filatelia Bolivia", fig_num=8, width_inch=6.0)

    # 3.5 Diagramas de estados
    add_h2(doc, "3.5 Diagramas de estados")
    add_p(doc, 
        "Las piezas de colección y las órdenes de compra transitan a través de máquinas de estados rigurosas que "
        "previenen operaciones inválidas:")

    # Figure 9: Estados Pedidos y Sellos
    est_ped = os.path.join(DIAGRAMS_DIR, "estados_pedidos_sellos.png")
    add_figure_image(doc, est_ped, "Diagrama de Estados — Ciclo de Vida de Pedidos y Clasificación de Sellos Postales", fig_num=9, width_inch=5.8)

    # Figure 10: Estados Bóveda y Despacho
    est_bov = os.path.join(DIAGRAMS_DIR, "estados_boveda_despacho.png")
    add_figure_image(doc, est_bov, "Diagrama de Estados — Custodia Física en Bóveda y Mesa de Despacho Glassine", fig_num=10, width_inch=5.8)

    # 3.6 Diagramas de secuencia
    add_h2(doc, "3.6 Diagramas de secuencia")
    add_p(doc, 
        "Los diagramas de secuencia ilustran la interacción temporal y el intercambio síncrono/asíncrono de mensajes "
        "entre los actores, la interfaz cliente, el middleware de autenticación, los controladores Laravel y la base de datos:")

    # Figure 11: Secuencia Login
    sec_auth = os.path.join(DIAGRAMS_DIR, "secuencia_autenticacion.png")
    add_figure_image(doc, sec_auth, "Diagrama de Secuencia — Autenticación, Verificación de Credenciales y Emisión Sanctum", fig_num=11, width_inch=5.8)

    # Figure 12: Secuencia Compra
    sec_buy = os.path.join(DIAGRAMS_DIR, "secuencia_compra_peritaje.png")
    add_figure_image(doc, sec_buy, "Diagrama de Secuencia — Peritaje Visual 10x y Checkout con Reserva Atómica ACID", fig_num=12, width_inch=5.8)

    # Figure 13: Secuencia Despacho
    sec_desp = os.path.join(DIAGRAMS_DIR, "secuencia_despacho_glassine.png")
    add_figure_image(doc, sec_desp, "Diagrama de Secuencia — Mesa de Despacho y Empaque Obligatorio en Papel Glassine", fig_num=13, width_inch=5.8)

    # Figure 14: Secuencia API Satélite
    sec_sat = os.path.join(DIAGRAMS_DIR, "secuencia_api_satelite.png")
    add_figure_image(doc, sec_sat, "Diagrama de Secuencia — Consumo Satélite por Correos Market con Token Encriptado", fig_num=14, width_inch=5.8)

    # 3.7 Diagrama de despliegue
    add_h2(doc, "3.7 Diagrama de despliegue")
    add_p(doc, 
        "El diagrama de despliegue detalla la topología de servidores físicos/virtuales, la segmentación de red, los puertos "
        "operativos y la terminación de protocolos de seguridad en la infraestructura productiva de la AGBC:")

    # Figure 15: Despliegue
    desp_img = os.path.join(DIAGRAMS_DIR, "diagrama_despliegue.png")
    add_figure_image(doc, desp_img, "Diagrama de Despliegue de la Infraestructura en Servidor Institucional de la AGBC", fig_num=15, width_inch=6.0)

    # 3.8 Mapa navegacional
    add_h2(doc, "3.8 Mapa navegacional")
    add_p(doc, 
        "El mapa navegacional describe la estructura jerárquica de navegación, distinguiendo claramente los itinerarios "
        "accesibles para el público general en el portal del coleccionista y las vistas operativas de la suite administrativa:")

    # Figure 16: Mapa Navegacional
    mapa_img = os.path.join(DIAGRAMS_DIR, "mapa_navegacional.png")
    add_figure_image(doc, mapa_img, "Mapa Navegacional Completo del Ecosistema Filatelia Bolivia (Público y Admin)", fig_num=16, width_inch=6.0)

print("doc_content_cap3 ready.")
