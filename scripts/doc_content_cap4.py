import os
from doc_common import (
    add_h1, add_h2, add_h3, add_p, add_bullet, add_callout, add_code_block,
    add_table_custom, add_figure_image, SCREENSHOTS_DIR, DIAGRAMS_DIR
)

def render_capitulo_4(doc):
    add_h1(doc, "CAPÍTULO 4 — DESARROLLO E IMPLEMENTACIÓN")
    
    # 4.1 Configuración del entorno y variables de entorno
    add_h2(doc, "4.1 Configuración del entorno y variables de entorno")
    add_p(doc, 
        "La configuración operativa y los parámetros de seguridad de Filatelia2 se centralizan mediante variables de entorno "
        "en archivos `.env` independientes para el backend Laravel y el frontend Next.js. Este desacoplamiento impide la "
        "filtración de secretos criptográficos en repositorios de control de versiones y permite adaptar la plataforma a "
        "diferentes escenarios (desarrollo local, homologación QA y producción institucional):")

    headers_env_be = ["Variable de Entorno (.env Backend)", "Valor de Ejemplo / Producción", "Descripción Técnica y Función"]
    rows_env_be = [
        ["APP_NAME", "FilateliaBolivia", "Identificador institucional de la aplicación en logs y notificaciones"],
        ["APP_ENV", "production", "Entorno de ejecución (deshabilita debug verboso en producción)"],
        ["APP_KEY", "base64:7KxP9...qW4=", "Clave maestra criptográfica de 256 bits para cifrado de tokens y sesiones"],
        ["APP_DEBUG", "false", "Bandera de depuración (debe permanecer en 'false' en entornos productivos)"],
        ["APP_URL", "https://api.filatelia.agbc.gob.bo", "URL pública canónica del backend API de la AGBC"],
        ["DB_CONNECTION", "pgsql", "Driver de base de datos relacional (PostgreSQL para producción / sqlite para local)"],
        ["DB_HOST", "127.0.0.1", "Dirección IP o socket Unix del servidor de base de datos PostgreSQL"],
        ["DB_PORT", "5432", "Puerto estándar de escucha del servicio PostgreSQL"],
        ["DB_DATABASE", "filatelia_db", "Nombre del esquema de base de datos institucional"],
        ["DB_USERNAME", "filatelia_user", "Usuario con privilegios estrictos sobre el esquema de filatelia"],
        ["DB_PASSWORD", "SecretPass2026!#", "Contraseña de alta entropía para autenticación en base de datos"],
        ["SANCTUM_STATEFUL_DOMAINS", "filatelia.agbc.gob.bo,localhost:3000", "Dominios autorizados para autenticación stateful por cookies SPA"],
        ["SESSION_DOMAIN", ".agbc.gob.bo", "Alcance de dominio para cookies de sesión con flag HttpOnly y SameSite"],
        ["GOOGLE_CLIENT_ID", "1029384756-xyz.apps.googleusercontent.com", "Identificador de cliente OAuth 2.0 para inicio de sesión federado"],
        ["MAIL_MAILER", "smtp", "Protocolo para despacho de notificaciones y recuperación de contraseñas"],
        ["MAIL_HOST", "mail.correos.gob.bo", "Servidor SMTP corporativo de la Agencia Boliviana de Correos"]
    ]
    add_table_custom(doc, "Variables de entorno requeridas en el Backend (Laravel 12)", headers_env_be, rows_env_be, [2.0, 2.2, 2.3], table_num=22)

    headers_env_fe = ["Variable de Entorno (.env Frontend)", "Valor de Ejemplo / Producción", "Descripción Técnica y Función"]
    rows_env_fe = [
        ["NEXT_PUBLIC_API_URL", "https://api.filatelia.agbc.gob.bo", "URL base para llamadas Fetch asíncronas desde el cliente Next.js"],
        ["NEXT_PUBLIC_APP_URL", "https://filatelia.agbc.gob.bo", "Dominio público institucional del portal de coleccionistas"],
        ["NEXT_PUBLIC_SITE_NAME", "Filatelia Bolivia — AGBC", "Nombre corporativo desplegado en títulos y metadatos OpenGraph"],
        ["NEXT_PUBLIC_SHOWCASE_ENABLED", "true", "Interruptor para habilitar la sincronización con vitrina satélite"],
        ["NEXT_PUBLIC_GOOGLE_CLIENT_ID", "1029384756-xyz.apps.googleusercontent.com", "Clave pública para inicializar el SDK de Google Identity Services"]
    ]
    add_table_custom(doc, "Variables de entorno requeridas en el Frontend (Next.js 16)", headers_env_fe, rows_env_fe, [2.2, 2.2, 2.1], table_num=23)

    # 4.2 Instalación paso a paso
    add_h2(doc, "4.2 Instalación paso a paso")
    add_p(doc, 
        "A continuación, se detalla el procedimiento técnico oficial para la puesta en marcha de Filatelia Bolivia "
        "en un servidor institucional con sistema operativo Ubuntu Linux o Windows Server:")

    inst_steps = (
        "# Paso 1: Clonar el repositorio oficial desde GitHub\n"
        "git clone https://github.com/JHFVM-DEV/filatelia-agbc.git filatelia\n"
        "cd filatelia\n\n"
        "# Paso 2: Instalación y configuración del Backend Laravel\n"
        "cd backend\n"
        "composer install --no-dev --optimize-autoloader\n"
        "cp .env.example .env\n"
        "php artisan key:generate\n\n"
        "# Paso 3: Configurar base de datos y ejecutar migraciones versionadas\n"
        "php artisan migrate --force\n"
        "php artisan db:seed --class=DatabaseSeeder\n\n"
        "# Paso 4: Vincular almacenamiento público para imágenes en alta resolución\n"
        "php artisan storage:link\n\n"
        "# Paso 5: Optimizar cachés de producción en Laravel\n"
        "php artisan config:cache\n"
        "php artisan route:cache\n"
        "php artisan view:cache\n\n"
        "# Paso 6: Instalación y compilación del Frontend Next.js\n"
        "cd ../frontend\n"
        "npm install\n"
        "cp .env.example .env.local\n"
        "npm run build\n\n"
        "# Paso 7: Ejecución con administrador de procesos PM2 (Producción)\n"
        "pm2 start npm --name 'filatelia-frontend' -- start -- -p 3000\n"
        "pm2 save && pm2 startup"
    )
    add_code_block(doc, inst_steps)

    # 4.3 Descripción de módulos del sistema
    add_h2(doc, "4.3 Descripción de módulos del sistema")
    add_p(doc, 
        "La plataforma Filatelia Bolivia está conformada por 23 subsistemas funcionales interconectados. A continuación, "
        "se presenta la memoria descriptiva de cada módulo, acompañada de su correspondiente evidencia visual capturada "
        "directamente en el entorno de pruebas y homologación de la AGBC:")

    modules_data = [
        ("01_portada.png", "Módulo 1: Portal Principal y Portada Institucional",
         "La portada principal de Filatelia Bolivia es la carta de presentación ante la comunidad de coleccionistas. "
         "Despliega un carrusel dinámico de piezas destacadas, acceso directo al catálogo temático, buscador facetado y "
         "enlaces institucionales a las normativas de certificación y preservación patrimonial.", 17),
        ("02_catalogo.png", "Módulo 2: Catálogo Filatélico Interactivo y Filtros",
         "Permite la exploración ágil del catálogo completo con filtros laterales por categoría temática (Fauna, Bicentenario, "
         "Historia), rango de valor facial en bolivianos y tipo de emisión. Las tarjetas presentan miniaturas en alta resolución, "
         "insignias de estado (MINT_NH / USED) y botón de compra rápida.", 18),
        ("03_ficha_tecnica.png", "Módulo 3: Ficha Técnica y Visor Lupa Macroscópica 10x",
         "La ficha técnica expone la información numismática oficial: año, tirada, dimensiones, método de impresión y estado de goma. "
         "Incorpora el visor Canvas con aumento 10x que permite a los coleccionistas inspeccionar el dentado y calcografía sin "
         "degradación de resolución.", 19),
        ("04_historia.png", "Módulo 4: Historia Postal y Patrimonio Numismático",
         "Módulo educativo y museográfico que documenta los hitos del correo boliviano, desde el chasqui precolombino hasta "
         "las emisiones conmemorativas contemporáneas, difundiendo la riqueza cultural del Estado.", 20),
        ("05_certificacion.png", "Módulo 5: Certificación y Guía de Autenticidad",
         "Expone las normas internacionales de tasación y grados de conservación de la Federación Internacional de Filatelia (FIP), "
         "brindando a los usuarios transparencia respecto a la originalidad y estado de las piezas custodiadas por la AGBC.", 21),
        ("06_registro.png", "Módulo 6: Registro y Acceso de Coleccionistas",
         "Interfaz de autenticación con doble canal: credenciales clásicas con validación de contraseña robusta e integración federada "
         "Google OAuth 2.0. Gestiona sesiones persistentes protegidas mediante tokens Sanctum.", 22),
        ("07_admin_dashboard.png", "Módulo 7: Cuadro de Mando Ejecutivo (Dashboard)",
         "Panel central para directivos de la AGBC. Presenta tarjetas de indicadores clave (KPIs): recaudación acumulada, pedidos en cola, "
         "piezas activas en catálogo y alertas de existencias críticas en bóveda.", 23),
        ("08_admin_pedidos.png", "Módulo 8: Gestión de Pedidos y Validación de Pagos",
         "Permite supervisar las órdenes de compra entrantes, consultar el detalle de estampillas solicitadas por el coleccionista, "
         "verificar la acreditación del pago y autorizar el paso a la mesa de preparación en almacén.", 24),
        ("09_admin_piezas.png", "Módulo 9: Curaduría y Catálogo Maestro de Piezas",
         "Herramienta integral de curaduría filatélica para dar de alta sellos, actualizar descripciones históricas, cargar fotografías "
         "maestras de anverso y reverso, y fijar el valor facial y precio comercial.", 25),
        ("10_admin_disponibilidad.png", "Módulo 10: Control de Disponibilidad Comercial de Compra",
         "Panel táctico que permite a los administradores activar o suspender la venta digital de estampillas específicas, "
         "impidiendo la compra en línea de piezas reservadas para archivo museográfico o diplomático.", 26),
        ("11_admin_categorias.png", "Módulo 11: Categorías Filatélicas Temáticas",
         "Permite crear y ordenar las categorías temáticas oficiales de Correos de Bolivia, gestionando sus slugs canónicos para "
         "un correcto posicionamiento en motores de búsqueda (SEO).", 27),
        ("12_admin_emisiones.png", "Módulo 12: Emisiones Conmemorativas y Decretos Supremos",
         "Registra los paquetes oficiales de emisiones emitidos por el Estado boliviano, asociando el número de Decreto Supremo "
         "autorizante, fecha de lanzamiento y tirada total aprobada por ley.", 28),
        ("13_admin_inventario.png", "Módulo 13: Inventario y Topografía Física de Bóveda",
         "Gestiona el stock atómico de piezas y asigna la ubicación física milimétrica dentro de la bóveda de seguridad central "
         "(Sala, Armario, Gaveta, Álbum y Sobre numerado).", 29),
        ("14_admin_mesa_despacho.png", "Módulo 14: Mesa de Despacho y Empaque en Papel Glassine",
         "Módulo crítico de preservación donde el operador extrae la pieza física y debe certificar obligatoriamente el empaque "
         "protector en sobre de papel glassine neutro libre de ácido antes de autorizar el despacho.", 30),
        ("15_admin_despacho.png", "Módulo 15: Logística Postal y Valijas de Distribución",
         "Consolida las órdenes empacadas en valijas postales oficiales de Correos de Bolivia, emite la guía de tránsito y asigna "
         "el código de seguimiento final para entrega al servicio postal.", 31),
        ("16_admin_logs.png", "Módulo 16: Visor de Logs del Servidor",
         "Herramienta de diagnóstico en tiempo real que permite al Super Administrador examinar excepciones del framework Laravel, "
         "peticiones anómalas y registros de error para soporte técnico.", 32),
        ("17_admin_metricas.png", "Módulo 17: Telemetría Web y Embudo Zero-PII",
         "Visualiza las métricas de tráfico y conversión capturadas por el script nativo `site-activity.js`. Respeta estrictamente "
         "las cabeceras Do Not Track (DNT) y anonimiza las sesiones con hashing seguro.", 33),
        ("18_admin_vitrina.png", "Módulo 18: Vitrina Postal Satélite Institucional",
         "Módulo de curaduría para seleccionar qué piezas postales se exportan dinámicamente hacia plataformas satélites asociadas, "
         "como el portal de comercio electrónico Correos Market.", 34),
        ("19_admin_api_keys.png", "Módulo 19: Gestión de Tokens de API de Acceso Satélite",
         "Emisión, supervisión y revocación inmediata de tokens de integración satélite cifrados mediante AES-256-CBC, con descarga "
         "de especificaciones técnicas en OpenAPI 3.0, Postman y Word.", 35),
        ("20_admin_users.png", "Módulo 20: Administración de Usuarios y Operadores",
         "Gestión del ciclo de vida de cuentas de usuarios: alta de operadores institucionales, verificación de correos electrónicos, "
         "bloqueo de cuentas sospechosas y reseteo administrativo de contraseñas.", 36),
        ("21_admin_roles_permisos.png", "Módulo 21: Matriz de Roles y Permisos RBAC",
         "Configuración granular de los permisos de acceso del paquete Spatie. Permite vincular permisos atómicos (ver, crear, editar, "
         "borrar) a los roles institucionales definidos.", 37),
        ("22_admin_pulse.png", "Módulo 22: Monitoreo de Salud y Rendimiento Pulse",
         "Cuadro de telemetría de Laravel Pulse que supervisa en tiempo real el consumo de CPU, uso de memoria RAM, consultas lentas a "
         "PostgreSQL y tiempo de respuesta medio de las rutas API.", 38),
        ("23_admin_fichas_almacen.png", "Módulo 23: Fichas Técnicas de Almacén y Custodia",
         "Generación de reportes técnicos y actas de custodia física para auditorías de inventario, detallando las existencias teóricas "
         "frente al conteo físico en bóveda.", 39)
    ]

    for filename, title, desc, fig_id in modules_data:
        add_h3(doc, title)
        add_p(doc, desc)
        img_path = os.path.join(SCREENSHOTS_DIR, filename)
        add_figure_image(doc, img_path, f"Interfaz de usuario — {title}", fig_num=fig_id, width_inch=5.8)

    # 4.4 Documentación de rutas y endpoints
    add_h2(doc, "4.4 Documentación de rutas y endpoints")
    add_p(doc, 
        "La API de Filatelia Bolivia sigue principios RESTful estrictos, retornando respuestas estructuradas en formato JSON "
        "con códigos de estado HTTP estandarizados (200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden, "
        "404 Not Found, 422 Unprocessable Entity):")

    headers_api = ["Método", "Ruta / Endpoint", "Autenticación", "Descripción y Payload JSON"]
    rows_api = [
        ["POST", "/api/analytics/events", "Pública (Throttled)", "Registra eventos de telemetría Zero-PII en cliente.\nPayload: { event_type: 'view_catalog', category: 'fauna' }"],
        ["GET", "/api/products", "Pública", "Listado público de piezas filatélicas con filtros (category, min_price, search).\nResp: { success: true, data: [ {...} ] }"],
        ["GET", "/api/products/{slug}", "Pública", "Ficha técnica completa de una pieza por su slug canónico.\nResp: { success: true, product: { code, name, face_value, price, stock... } }"],
        ["GET", "/api/categories", "Pública", "Listado de categorías temáticas oficiales activas."],
        ["GET", "/api/emissions", "Pública", "Catálogo de emisiones conmemorativas con decreto supremo y tirada."],
        ["POST", "/api/orders", "Pública / Autenticada", "Crea una orden de compra filatélica con reserva atómica de stock.\nPayload: { items: [{ product_id: 1, quantity: 2 }], customer_email: '...' }"],
        ["GET", "/api/tracking/{code}", "Pública", "Consulta el itinerario y estado de una valija postal por código único."],
        ["GET", "/api/external/showcase", "API Token Bearer", "Catálogo para vitrina satélite (Correos Market) con URLs absolutas."],
        ["POST", "/api/auth/login", "Pública", "Autentica credenciales y emite token Bearer Sanctum.\nPayload: { email: '...', password: '...' }"],
        ["POST", "/api/auth/google", "Pública", "Valida ID Token de Google Identity Services y sincroniza perfil."],
        ["GET", "/api/profile", "Sanctum Authed", "Retorna perfil del coleccionista autenticado y su historial de órdenes."],
        ["GET", "/api/admin/dashboard-stats", "Sanctum (Admin)", "Reporta métricas consolidadas: recaudación, pedidos y piezas."],
        ["GET", "/api/admin/orders", "Sanctum (Orders)", "Lista todas las órdenes con filtros por estado (pendiente, pagado)."],
        ["PATCH", "/api/admin/orders/{id}/status", "Sanctum (Orders)", "Actualiza el estado de la orden (ej. de 'pendiente' a 'pagado')."],
        ["GET", "/api/admin/inventory", "Sanctum (Vault)", "Inventario completo de piezas con coordenadas topográficas en bóveda."],
        ["POST", "/api/admin/inventory/adjust", "Sanctum (Vault)", "Ajusta existencias atómicas con registro de justificación técnica."],
        ["GET", "/api/admin/dispatch-queue", "Sanctum (Dispatch)", "Cola de órdenes pagadas listas para extracción y mesa de empaque."],
        ["POST", "/api/admin/dispatch-queue/{id}/glassine", "Sanctum (Dispatch)", "Certifica empaque obligatorio en sobre de papel glassine."],
        ["POST", "/api/admin/dispatch-queue/confirm", "Sanctum (Dispatch)", "Confirma despacho, genera número de valija y marca 'En Tránsito'."],
        ["GET", "/api/admin/revaluations", "Sanctum (Admin)", "Historial de revalorizaciones de piezas con justificación de plusvalía."],
        ["POST", "/api/admin/revalue-product", "Sanctum (Admin)", "Registra un nuevo precio de catálogo para una pieza con acta técnica."],
        ["GET", "/api/admin/api-tokens", "Sanctum (SuperAdmin)", "Lista tokens satélites emitidos con fecha de expiración y estado."],
        ["POST", "/api/admin/api-tokens", "Sanctum (SuperAdmin)", "Genera un nuevo token de integración encriptado mediante AES-256-CBC."],
        ["DELETE", "/api/admin/api-tokens/{id}", "Sanctum (SuperAdmin)", "Revoca de inmediato un token satélite ante sospecha de compromiso."]
    ]
    add_table_custom(doc, "Catálogo oficial de endpoints RESTful de la plataforma", headers_api, rows_api, [0.8, 2.3, 1.4, 2.0], table_num=24)

    # 4.5 Base de datos: scripts y estructura
    add_h2(doc, "4.5 Base de datos: scripts y estructura")
    add_p(doc, 
        "A continuación, se presenta la especificación DDL (Data Definition Language) de las tablas maestras de la base "
        "de datos relacional PostgreSQL, modeladas con tipos de datos óptimos, claves primarias autoincrementales, restricciones "
        "de clave foránea con integridad referencial e índices para optimización de consultas:")

    ddl_sql = (
        "-- ==========================================================================\n"
        "-- ESQUEMA DDL DE LA PLATAFORMA FILATELIA BOLIVIA (FILATELIA2)\n"
        "-- Motor: PostgreSQL 16  |  Integridad: Transaccional ACID\n"
        "-- ==========================================================================\n\n"
        "-- 1. TABLA DE USUARIOS Y OPERADORES\n"
        "CREATE TABLE users (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    name VARCHAR(255) NOT NULL,\n"
        "    email VARCHAR(255) UNIQUE NOT NULL,\n"
        "    password VARCHAR(255) NOT NULL,\n"
        "    google_id VARCHAR(255) UNIQUE,\n"
        "    phone VARCHAR(30),\n"
        "    address TEXT,\n"
        "    city VARCHAR(100),\n"
        "    is_active BOOLEAN NOT NULL DEFAULT true,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),\n"
        "    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n"
        "CREATE INDEX idx_users_email ON users(email);\n\n"
        "-- 2. TABLA DE CATEGORÍAS TEMÁTICAS\n"
        "CREATE TABLE categories (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    name VARCHAR(100) NOT NULL,\n"
        "    slug VARCHAR(100) UNIQUE NOT NULL,\n"
        "    description TEXT,\n"
        "    is_active BOOLEAN NOT NULL DEFAULT true,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),\n"
        "    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n\n"
        "-- 3. TABLA DE EMISIONES CONMEMORATIVAS OFICIALES\n"
        "CREATE TABLE emissions (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    title VARCHAR(255) NOT NULL,\n"
        "    slug VARCHAR(255) UNIQUE NOT NULL,\n"
        "    decree_number VARCHAR(100),\n"
        "    launch_date DATE NOT NULL,\n"
        "    print_run INTEGER NOT NULL DEFAULT 0,\n"
        "    historical_notes TEXT,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),\n"
        "    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n\n"
        "-- 4. TABLA MAESTRA DE PIEZAS POSTALES Y BÓVEDA\n"
        "CREATE TABLE products (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    category_id BIGINT REFERENCES categories(id) ON DELETE RESTRICT,\n"
        "    emission_id BIGINT REFERENCES emissions(id) ON DELETE SET NULL,\n"
        "    code VARCHAR(50) UNIQUE NOT NULL,\n"
        "    name VARCHAR(255) NOT NULL,\n"
        "    slug VARCHAR(255) UNIQUE NOT NULL,\n"
        "    face_value NUMERIC(10,2) NOT NULL DEFAULT 0.00,\n"
        "    price NUMERIC(10,2) NOT NULL,\n"
        "    stock INTEGER NOT NULL DEFAULT 0,\n"
        "    condition VARCHAR(20) NOT NULL DEFAULT 'MINT_NH',\n"
        "    is_available_for_purchase BOOLEAN NOT NULL DEFAULT true,\n"
        "    in_showcase BOOLEAN NOT NULL DEFAULT false,\n"
        "    vault_room VARCHAR(50) DEFAULT 'Boveda Central',\n"
        "    vault_cabinet VARCHAR(50) DEFAULT 'Armario A1',\n"
        "    vault_drawer VARCHAR(50) DEFAULT 'Gaveta 01',\n"
        "    vault_album VARCHAR(50) DEFAULT 'Album 2026',\n"
        "    vault_envelope VARCHAR(50) DEFAULT 'Sobre 001',\n"
        "    image_url TEXT,\n"
        "    reverse_image_url TEXT,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),\n"
        "    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n"
        "CREATE INDEX idx_products_slug ON products(slug);\n"
        "CREATE INDEX idx_products_category ON products(category_id);\n\n"
        "-- 5. TABLA DE ÓRDENES Y PEDIDOS\n"
        "CREATE TABLE orders (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    user_id BIGINT REFERENCES users(id) ON DELETE SET NULL,\n"
        "    order_code VARCHAR(50) UNIQUE NOT NULL,\n"
        "    customer_name VARCHAR(150) NOT NULL,\n"
        "    customer_email VARCHAR(150) NOT NULL,\n"
        "    total_amount NUMERIC(10,2) NOT NULL,\n"
        "    status VARCHAR(30) NOT NULL DEFAULT 'pendiente',\n"
        "    payment_method VARCHAR(50) DEFAULT 'transferencia',\n"
        "    tracking_code VARCHAR(60) UNIQUE NOT NULL,\n"
        "    glassine_verified BOOLEAN NOT NULL DEFAULT false,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),\n"
        "    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n"
        "CREATE INDEX idx_orders_tracking ON orders(tracking_code);\n"
        "CREATE INDEX idx_orders_status ON orders(status);\n\n"
        "-- 6. TABLA DE ITEMS DE LA ORDEN\n"
        "CREATE TABLE order_items (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    order_id BIGINT NOT NULL REFERENCES orders(id) ON DELETE CASCADE,\n"
        "    product_id BIGINT NOT NULL REFERENCES products(id) ON DELETE RESTRICT,\n"
        "    quantity INTEGER NOT NULL CHECK (quantity > 0),\n"
        "    unit_price NUMERIC(10,2) NOT NULL,\n"
        "    subtotal NUMERIC(10,2) NOT NULL,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n\n"
        "-- 7. TABLA DE BITÁCORA DE REVALORIZACIONES (PLUSVALÍA)\n"
        "CREATE TABLE revaluations (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    product_id BIGINT NOT NULL REFERENCES products(id) ON DELETE CASCADE,\n"
        "    user_id BIGINT NOT NULL REFERENCES users(id) ON DELETE RESTRICT,\n"
        "    previous_price NUMERIC(10,2) NOT NULL,\n"
        "    new_price NUMERIC(10,2) NOT NULL,\n"
        "    rationale TEXT NOT NULL,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");\n\n"
        "-- 8. TABLA DE TOKENS DE INTEGRACIÓN SATÉLITE CIFRADOS\n"
        "CREATE TABLE personal_access_tokens (\n"
        "    id BIGSERIAL PRIMARY KEY,\n"
        "    tokenable_type VARCHAR(255) NOT NULL,\n"
        "    tokenable_id BIGINT NOT NULL,\n"
        "    name VARCHAR(255) NOT NULL,\n"
        "    token VARCHAR(64) UNIQUE NOT NULL,\n"
        "    encrypted_token TEXT,\n"
        "    abilities TEXT,\n"
        "    last_used_at TIMESTAMPTZ,\n"
        "    expires_at TIMESTAMPTZ,\n"
        "    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),\n"
        "    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()\n"
        ");"
    )
    add_code_block(doc, ddl_sql)

    # 4.6 Credenciales de prueba por rol
    add_h2(doc, "4.6 Credenciales de prueba por rol")
    add_p(doc, 
        "Para los ensayos de control de calidad (QA) y auditoría previa al pase a producción, el semillero institucional "
        "`DatabaseSeeder` provisiona cuentas preconfiguradas con diferentes jerarquías RBAC:")

    headers_cred = ["Rol Institucional", "Identificador / Email", "Alcance de Permisos Autorizados", "Entorno"]
    rows_cred = [
        ["Super Administrador", "admin@correos.gob.bo", "Acceso irrestricto: usuarios, roles RBAC, auditoría forense, tokens satélite", "Homologación QA"],
        ["Administrador Filatélico", "filatelia@correos.gob.bo", "Curaduría del catálogo, alta de piezas, revalorizaciones, cupos de compra", "Homologación QA"],
        ["Encargado de Bóveda", "almacen@correos.gob.bo", "Gestión de stock, coordenadas físicas topográficas, ajustes de inventario", "Homologación QA"],
        ["Operador de Despacho", "despacho@correos.gob.bo", "Mesa de despacho, verificación forzada de papel glassine, valijas postales", "Homologación QA"],
        ["Coleccionista Registrado", "cliente@correos.gob.bo", "Exploración de catálogo, peritaje lupa 10x, compra, perfil y seguimiento", "Homologación QA"]
    ]
    add_table_custom(doc, "Cuentas institucionales para pruebas de homologación y control de calidad", headers_cred, rows_cred, [1.5, 1.8, 2.5, 0.7], table_num=25)

    add_callout(doc, "Política de Seguridad de Credenciales en Producción",
        "Por estrictas normas de seguridad de la Agencia Boliviana de Correos, las contraseñas reales de producción nunca "
        "deben almacenarse en código ni en documentos técnicos. La inicialización en producción exige que cada operador "
        "establezca su propia contraseña mediante el flujo de primer acceso seguro.")

    # 4.7 Flujograma del proceso principal
    add_h2(doc, "4.7 Flujograma del proceso principal")
    add_p(doc, 
        "El flujograma modela secuencialmente el ciclo operativo maestro de Filatelia Bolivia, integrando desde la "
        "búsqueda y peritaje con lupa 10x por parte del coleccionista hasta la verificación atómica en bóveda, el empaque "
        "protector en papel glassine en la mesa de despacho y la generación de la valija postal:")

    # Figure 40: Flujograma
    flujo_img = os.path.join(DIAGRAMS_DIR, "flujograma_proceso_principal.png")
    add_figure_image(doc, flujo_img, "Flujograma del Proceso Filatélico Integral (Peritaje, Bóveda y Mesa Glassine)", fig_num=40, width_inch=5.8)

print("doc_content_cap4 ready.")
