import os
from doc_common import (
    add_h1, add_h2, add_h3, add_p, add_bullet, add_callout, 
    add_table_custom, add_figure_image, DIAGRAMS_DIR
)

def render_capitulo_2(doc):
    add_h1(doc, "CAPÍTULO 2 — ANÁLISIS DE REQUISITOS")
    
    # 2.1 Descripción del contexto y necesidad
    add_h2(doc, "2.1 Descripción del contexto y necesidad")
    add_p(doc, 
        "La Agencia Boliviana de Correos (AGBC), en su calidad de operador público oficial del servicio postal en Bolivia, "
        "alberga bajo su custodia un inestimable patrimonio histórico y cultural constituido por sellos conmemorativos, "
        "hojas de recuerdo, pruebas de imprenta y sobres de primer día que datan desde las primeras emisiones republicanas. "
        "No obstante, con anterioridad al despliegue de Filatelia2, los procesos de catalogación, preservación y venta "
        "se encontraban fuertemente condicionados por mecanismos manuales y no integrados:")
    
    add_bullet(doc, "El registro de piezas se realizaba en libros de actas físicos y planillas Excel locales, sin trazabilidad de movimientos ni control de acceso auditado.", bold_prefix="• Falta de inventario centralizado y sincronizado: ")
    add_bullet(doc, "Los coleccionistas radicados fuera de la ciudad de La Paz o en el extranjero debían recurrir a terceros o esperar ferias presenciales esporádicas para adquirir sellos bolivianos.", bold_prefix="• Inaccesibilidad geográfica y comercial: ")
    add_bullet(doc, "La manipulación física constante de las estampillas en ventanilla para inspeccionar su dentado y goma ocasionaba desgastes irreversibles y pérdida de la condición 'Mint Never Hinged'.", bold_prefix="• Riesgo de deterioro físico del patrimonio: ")
    add_bullet(doc, "Las decisiones sobre ajuste de precios de piezas que adquirían plusvalía en el mercado filatélico internacional carecían de un expediente técnico histórico que sustentara el valor comercial frente al valor facial.", bold_prefix="• Vulnerabilidad en la fijación de precios y plusvalía: ")

    add_p(doc, 
        "Objetivo General: Diseñar, desarrollar e implementar una plataforma web transaccional e interactiva "
        "que centralice el catálogo patrimonial, habilite el peritaje microscópico digital, optimice la custodia en bóveda "
        "y estandarice el despacho postal con empaque en papel glassine neutro, garantizando la soberanía de la información "
        "y la modernización de los servicios de Correos de Bolivia.")

    add_p(doc, "Objetivos Específicos:")
    add_bullet(doc, "Construir un catálogo web reactivo con visor macroscópico 10x basado en Canvas para inspección de filigranas, dentado y calcografía sin recompresión de imagen.")
    add_bullet(doc, "Desarrollar un modelo relacional de topografía física en bóveda (armario, gaveta, álbum, sobre) con reserva atómica de existencias para neutralizar sobreventas concurrentes.")
    add_bullet(doc, "Implementar la Mesa de Despacho con flujo forzado de validación de empaque en sobre protector de papel glassine neutro libre de ácido.")
    add_bullet(doc, "Crear un subsistema de interoperabilidad mediante tokens de acceso personal encriptados (AES-256-CBC) para abastecer a vitrinas satélites como Correos Market.")
    add_bullet(doc, "Diseñar un módulo de telemetría de demanda filatélica con privacidad estricta (Zero-PII), conforme a normas internacionales de protección de datos.")

    # 2.2 Requerimientos de instalación y entorno
    add_h2(doc, "2.2 Requerimientos de instalación y entorno")
    add_p(doc, 
        "Para garantizar el funcionamiento óptimo, la alta disponibilidad y la integridad transaccional de Filatelia2 "
        "en los entornos de desarrollo, pruebas y producción institucional de la AGBC, se han determinado los siguientes "
        "requerimientos de infraestructura:")

    headers_hw = ["Componente de Hardware", "Entorno de Producción (Servidor)", "Estación de Trabajo (Operador)", "Cliente Coleccionista (Navegador)"]
    rows_hw = [
        ["Procesador (CPU)", "4 vCPU / 8 Cores x86_64 (2.4 GHz+)", "Intel Core i3 / AMD Ryzen 3 (2.0 GHz+)", "Cualquier CPU moderna (Móvil o PC)"],
        ["Memoria RAM", "8 GB DDR4 (16 GB recomendado)", "4 GB DDR4 (8 GB recomendado)", "2 GB RAM disponible para navegador"],
        ["Almacenamiento en Disco", "80 GB SSD NVMe (con respaldo externo)", "10 GB libres en disco", "Caché estándar de navegador (500 MB)"],
        ["Conectividad de Red", "100 Mbps simétrico con IP pública fija", "Banda ancha 5 Mbps (Red interna AGBC)", "Conexión a Internet 2 Mbps o datos móviles"],
        ["Resolución de Pantalla", "N/A (Acceso por SSH y Web)", "1366 x 768 píxeles mínimo (1080p óptimo)", "Responsivo (desde 360px en móviles hasta 4K)"]
    ]
    add_table_custom(doc, "Requerimientos de hardware mínimos y recomendados", headers_hw, rows_hw, [1.5, 1.8, 1.6, 1.6], table_num=3)

    headers_sw = ["Elemento de Software", "Especificación Requerida", "Versión Homologada", "Rol en el Ecosistema"]
    rows_sw = [
        ["Sistema Operativo Servidor", "Ubuntu Server LTS o Debian Linux", "24.04 LTS / 12 Bookworm", "Base de ejecución del servidor institucional"],
        ["Servidor Web / Reverse Proxy", "Nginx Engine", "1.24+ / 1.26+", "Proxy inverso, terminación SSL/TLS y compresión Gzip"],
        ["Intérprete de Backend", "PHP con extensiones pdo, pgsql, mbstring", "8.2.x o 8.3.x", "Motor de ejecución del backend Laravel 12"],
        ["Entorno de Ejecución Frontend", "Node.js (LTS Activo)", "20.x o 22.x LTS", "Servidor de renderizado Next.js y empaquetador"],
        ["Gestor de Paquetes PHP", "Composer", "2.7+", "Resolución de dependencias Laravel y Sanctum"],
        ["Gestor de Paquetes Node", "npm o pnpm", "10.x / 9.x", "Gestión de librerías React, Lucide y Tailwind"],
        ["Motor de Base de Datos", "PostgreSQL Server / SQLite3", "16.2 / 3.45+", "Persistencia relacional y transaccionalidad ACID"],
        ["Certificados de Seguridad", "Certificado SSL/TLS X.509", "Let's Encrypt o AGBC CA", "Cifrado integral de tráfico HTTPS en tránsito"]
    ]
    add_table_custom(doc, "Requerimientos de software y entorno de ejecución", headers_sw, rows_sw, [1.5, 1.6, 1.4, 2.0], table_num=4)

    # 2.3 Requerimientos funcionales
    add_h2(doc, "2.3 Requerimientos funcionales")
    add_p(doc, 
        "Los requerimientos funcionales especifican las acciones, comportamientos y servicios directos que el sistema "
        "provee a los usuarios. Se estructuran mediante códigos unívocos (RF-XX) agrupados por áreas funcionales:")

    headers_rf = ["Código", "Módulo Funcional", "Descripción del Requerimiento Funcional", "Rol Requerido"]
    rows_rf = [
        ["RF-01", "Autenticación", "Permitir el inicio de sesión con email y contraseña cifrada, emitiendo un token Sanctum.", "Público / Coleccionista"],
        ["RF-02", "Autenticación", "Proveer acceso federado mediante Google OAuth 2.0 con vinculación automática de cuenta.", "Público / Coleccionista"],
        ["RF-03", "Autenticación", "Gestionar la recuperación de contraseña mediante envío seguro de código por correo.", "Público / Coleccionista"],
        ["RF-04", "Perfil Coleccionista", "Permitir la consulta y edición de datos personales, teléfono y dirección postal de envío.", "Coleccionista Autenticado"],
        ["RF-05", "Catálogo Público", "Listar piezas postales con filtros facetados por categoría temática, emisión conmemorativa y precio.", "Público General"],
        ["RF-06", "Catálogo Público", "Exponer la ficha técnica detallada de cada sello con especificaciones de tirada, goma y dimensiones.", "Público General"],
        ["RF-07", "Peritaje Lupa 10x", "Permitir la inspección macroscópica de anverso y reverso del sello mediante HTML5 Canvas interactivo.", "Público General"],
        ["RF-08", "Carrito de Compras", "Añadir piezas al carrito, validar stock en tiempo real y calcular el subtotal de la compra.", "Público General"],
        ["RF-09", "Órdenes y Checkout", "Procesar el pedido filatélico con reserva de stock atómica y asignación de código de seguimiento.", "Público / Coleccionista"],
        ["RF-10", "Seguimiento Postal", "Consultar el estado del envío mediante código de rastreo unívoco sin requerir autenticación.", "Público General"],
        ["RF-11", "Certificación", "Presentar las guías de conservación, grados de peritaje (MINT_NH, USED) y normas filatélicas.", "Público General"],
        ["RF-12", "Historia Postal", "Desplegar reseñas históricas y material conmemorativo del patrimonio numismático boliviano.", "Público General"],
        ["RF-13", "Admin Dashboard", "Presentar cuadro de mando con métricas ejecutivas: recaudación, órdenes activas y stock crítico.", "Super Admin / Filatélico"],
        ["RF-14", "Admin Pedidos", "Visualizar el listado consolidado de pedidos, filtrar por estado y registrar validación de pago.", "Super Admin / Filatélico"],
        ["RF-15", "Curaduría Piezas", "Crear, editar, activar/desactivar y actualizar metadatos técnicos e imágenes de sellos postales.", "Administrador Filatélico"],
        ["RF-16", "Disponibilidad Compra", "Habilitar o restringir selectivamente la venta en línea por pieza, fijando cupos máximos.", "Administrador Filatélico"],
        ["RF-17", "Categorías Temáticas", "Administrar categorías del catálogo (fauna, próceres, bicentenario, etc.) con sus slugs unívocos.", "Administrador Filatélico"],
        ["RF-18", "Emisiones Postales", "Registrar emisiones conmemorativas vinculando número de Decreto Supremo y tirada autorizada.", "Administrador Filatélico"],
        ["RF-19", "Bóveda Topográfica", "Asignar y auditar la ubicación física atómica de cada lote (Sala, Armario, Gaveta, Álbum, Sobre).", "Encargado de Bóveda"],
        ["RF-20", "Ajustes de Inventario", "Registrar ingresos, mermas o reubicaciones de stock con justificación técnica y firma de usuario.", "Encargado de Bóveda"],
        ["RF-21", "Mesa de Despacho", "Listar órdenes pagadas pendientes de preparación física y verificar extracción desde bóveda.", "Operador de Despacho"],
        ["RF-22", "Empaque Glassine", "Exigir y registrar el empaque obligatorio en sobre de papel glassine neutro antes del despacho.", "Operador de Despacho"],
        ["RF-23", "Logística y Valijas", "Generar guía de despacho, asociar número de valija postal oficial y marcar estado 'En Tránsito'.", "Operador de Despacho"],
        ["RF-24", "Vitrina Satélite", "Seleccionar piezas postales destacadas para publicación en vitrinas externas (Correos Market).", "Super Administrador"],
        ["RF-25", "Tokens de API", "Generar tokens de acceso personal con encriptación AES-256-CBC y revocación instantánea.", "Super Administrador"],
        ["RF-26", "Exportación Contratos", "Exportar dinámicamente la especificación técnica en OpenAPI 3.0, Postman v2.1, Markdown y Word.", "Super Administrador"],
        ["RF-27", "Auditoría de Acciones", "Registrar de forma inmutable cada mutación sobre datos sensibles (usuario, IP, acción, payload).", "Super Administrador"],
        ["RF-28", "Revalorizaciones", "Registrar incrementos de precio de catálogo justificando la plusvalía patrimonial del sello.", "Super Admin / Filatélico"],
        ["RF-29", "Telemetría Zero-PII", "Capturar eventos de embudo y demanda comercial anonimizando identificadores con la APP_KEY.", "Público (Automático)"],
        ["RF-30", "Roles y Permisos", "Gestionar la asignación dinámica de permisos sobre módulos mediante la matriz RBAC de Spatie.", "Super Administrador"],
        ["RF-31", "Monitoreo Pulse", "Supervisar el estado de salud del sistema, consumo de memoria, tiempos de respuesta y errores.", "Super Administrador"],
        ["RF-32", "Visor de Logs", "Inspeccionar las excepciones del servidor y depurar incidentes técnicos en tiempo real.", "Super Administrador"]
    ]
    add_table_custom(doc, "Catálogo consolidado de Requerimientos Funcionales (RF)", headers_rf, rows_rf, [0.8, 1.4, 3.2, 1.1], table_num=5)

    # 2.4 Requerimientos no funcionales
    add_h2(doc, "2.4 Requerimientos no funcionales")
    add_p(doc, 
        "Los requerimientos no funcionales definen los atributos de calidad, rendimiento, restricciones de seguridad "
        "y lineamientos arquitectónicos que rigen el comportamiento global de la plataforma:")

    headers_rnf = ["Código", "Criterio de Calidad", "Especificación Técnica del Requerimiento No Funcional", "Métrica de Verificación"]
    rows_rnf = [
        ["RNF-01", "Rendimiento Web", "El tiempo de carga inicial del catálogo público no debe exceder 1.2 segundos; las consultas de API sub-800ms.", "Lighthouse Performance > 90 / TTFB < 200ms"],
        ["RNF-02", "Seguridad Criptográfica", "Cifrado de tokens de integración satélite mediante AES-256-CBC y hashing de credenciales con Argon2id.", "Auditoría de código estática y pruebas de penetración"],
        ["RNF-03", "Transaccionalidad ACID", "Toda modificación de inventario durante el checkout debe ejecutarse dentro de una transacción DB con bloqueo atómico.", "Pruebas de concurrencia y ausencia de condiciones de carrera"],
        ["RNF-04", "Privacidad de Datos", "La telemetría no debe almacenar PII (Zero-PII) y debe abstenerse de recopilar si DNT o GPC están activos.", "Auditoría de cabeceras HTTP y hashing unidireccional"],
        ["RNF-05", "Disponibilidad", "El ecosistema en producción debe garantizar una disponibilidad continua del 99.5% en horario hábil.", "Monitoreo continuo de uptime mediante Laravel Pulse"],
        ["RNF-06", "Compatibilidad", "La aplicación debe operar con fluidez en navegadores Chrome, Firefox, Edge y Safari modernos.", "Pruebas de renderizado multiplataforma en escritorio y móvil"],
        ["RNF-07", "Responsividad", "La interfaz de usuario debe adaptarse fluidamente a dispositivos móviles, tablets y monitores de alta resolución.", "Diseño responsivo validado en resoluciones desde 360px"],
        ["RNF-08", "Control de Acceso (RBAC)", "Toda ruta y mutación administrativa debe verificar autorización mediante middleware Sanctum y Spatie.", "Verificación estricta de HTTP 403 Forbidden"],
        ["RNF-09", "Integridad de Archivos", "Las imágenes de sellos postales deben almacenarse con compresión sin pérdidas para preservar el peritaje 10x.", "Inspección visual macroscópica de resolución de escaneo"],
        ["RNF-10", "Trazabilidad Total", "Toda acción sobre pedidos, stock o precios debe quedar asentada con ID de usuario, IP y timestamp.", "Consulta de tabla audit_logs ante cada evento crítico"],
        ["RNF-11", "Usabilidad Filatélica", "La navegación debe emplear terminología estándar de la Federación Internacional de Filatelia (FIP).", "Validación heurística con peritos numismáticos de la AGBC"],
        ["RNF-12", "Mantenibilidad", "El código debe adhering a estándares PSR-12 en PHP y ESLint estricto en TypeScript con tipado completo.", "Validación automatizada en pipeline de integración"]
    ]
    add_table_custom(doc, "Catálogo consolidado de Requerimientos No Funcionales (RNF)", headers_rnf, rows_rnf, [0.8, 1.4, 3.1, 1.2], table_num=6)

    # 2.5 Historias de usuario
    add_h2(doc, "2.5 Historias de usuario")
    add_p(doc, 
        "Bajo el enfoque de metodologías ágiles de desarrollo de software, se redactaron historias de usuario (HU) "
        "que capturan las necesidades funcionales desde la perspectiva de cada rol del sistema, acompañadas de sus "
        "criterios de aceptación verificables:")

    user_stories = [
        ("HU-01", "Registro e Inicio de Sesión de Coleccionistas", "Coleccionista",
         "Crear una cuenta personal o iniciar sesión con mis credenciales o Google",
         "Poder adquirir piezas postales, guardar mi historial y recibir valijas a mi nombre.",
         ["El formulario valida formato de email y contraseña con un mínimo de 8 caracteres.",
          "Se permite iniciar sesión mediante el botón federado de Google OAuth 2.0.",
          "El sistema emite un token de sesión seguro y carga el perfil del coleccionista."], "Alta", "3 pts"),
        ("HU-02", "Exploración y Filtrado del Catálogo Filatélico", "Coleccionista",
         "Filtrar estampillas por categoría temática, año de emisión y rango de precio",
         "Encontrar con rapidez piezas conmemorativas de mi interés para mi colección.",
         ["La búsqueda actualiza los resultados en tiempo real sin recargar la página completa.",
          "Se muestran insignias de estado: 'MINT_NH', 'USED' y disponibilidad de compra.",
          "Al hacer clic en una tarjeta, se redirige a la ficha técnica con slug canónico."], "Alta", "5 pts"),
        ("HU-03", "Peritaje Macroscópico con Lupa 10x", "Coleccionista / Perito",
         "Inspeccionar detalles de impresión, filigrana y dentado con un visor macroscópico",
         "Verificar la autenticidad y el grado de conservación de la pieza antes de adquirirla.",
         ["El visor en Canvas amplía la imagen original a 10x siguiendo las coordenadas del puntero.",
          "Se permite alternar entre la vista del anverso y del reverso de la estampilla.",
          "La imagen se carga en resolución nativa sin artefactos de recompresión."], "Alta", "8 pts"),
        ("HU-04", "Adquisición de Piezas y Generación de Pedido", "Coleccionista",
         "Añadir piezas al carrito de compras y completar el checkout con dirección de envío",
         "Asegurar la compra formal de las estampillas antes de que se agote su tirada limitada.",
         ["El sistema descuenta atómicamente el stock en bóveda durante la confirmación.",
          "Se genera un código de orden único (ej. ORD-2026-XXXX) y código de rastreo.",
          "El usuario recibe un comprobante digital con el detalle de items y tarifa postal."], "Alta", "8 pts"),
        ("HU-05", "Seguimiento Postal en Tiempo Real", "Coleccionista",
         "Ingresar mi código de rastreo en el portal público",
         "Conocer el estado del despacho y la valija postal sin necesidad de iniciar sesión.",
         ["La consulta expone la línea de tiempo: Pendiente -> Pagado -> En Preparación -> En Tránsito -> Entregado.",
          "Se muestra la fecha y hora de cada transición de estado.",
          "Si el código no existe, se muestra un mensaje informativo de ayuda."], "Media", "3 pts"),
        ("HU-06", "Panel de Control y Estadísticas Ejecutivas", "Super Administrador",
         "Visualizar un cuadro de mando con las métricas consolidadas del sistema",
         "Tomar decisiones estratégicas sobre inventario, ventas y recaudación institucional.",
         ["El panel reporta total recaudado en Bs, órdenes pagadas, piezas activas y stock bajo.",
          "Muestra gráficos de demanda por categoría y volumen de pedidos en el tiempo.",
          "Los datos se actualizan automáticamente al ingresar al dashboard."], "Alta", "5 pts"),
        ("HU-07", "Curaduría y Catálogo Maestro de Piezas", "Administrador Filatélico",
         "Crear, editar y actualizar los datos técnicos e imágenes de sellos postales",
         "Mantener actualizada la información numismática oficial ofrecida al público.",
         ["Permite cargar imágenes en alta definición para anverso y reverso.",
          "Valida campos obligatorios: código, nombre, valor facial, precio de venta y stock.",
          "Genera automáticamente el slug amigable para optimización en motores de búsqueda."], "Alta", "5 pts"),
        ("HU-08", "Control de Disponibilidad Comercial de Compra", "Administrador Filatélico",
         "Habilitar o suspender la venta digital de ciertas piezas de colección",
         "Proteger ejemplares únicos para custodia museográfica o dosificar tiradas conmemorativas.",
         ["Un interruptor permite alternar el estado 'Disponible para Compra' por pieza.",
          "Permite definir cupos máximos de compra por usuario para evitar acaparamiento.",
          "Las piezas suspendidas siguen visibles en el catálogo en modo 'Solo Exhibición'."], "Media", "3 pts"),
        ("HU-09", "Asignación Topográfica en Bóveda", "Encargado de Bóveda",
         "Registrar la ubicación física exacta de cada lote dentro de la bóveda de Correos",
         "Localizar de forma inmediata cualquier estampilla ante una orden de compra o auditoría.",
         ["Se capturan cinco coordenadas físicas: Sala, Armario, Gaveta, Álbum y Sobre.",
          "El sistema muestra la ubicación en las órdenes de despacho para facilitar el picking.",
          "Toda reubicación queda asentada en la bitácora con firma del operador."], "Alta", "5 pts"),
        ("HU-10", "Mesa de Despacho y Empaque en Papel Glassine", "Operador de Despacho",
         "Verificar físicamente la pieza y registrar el empaque en sobre protector libre de ácido",
         "Garantizar la conservación integral de la goma del sello durante el transporte postal.",
         ["El sistema exige marcar la casilla obligatoria 'Empaque Glassine Verificado'.",
          "No se permite confirmar el despacho sin haber cumplido este paso de preservación.",
          "Queda constancia del operador responsable y la hora exacta del ensobretado."], "Alta", "5 pts"),
        ("HU-11", "Despacho y Generación de Valijas Postales", "Operador de Despacho",
         "Agrupar órdenes preparadas y generar el despacho a valija postal oficial",
         "Entregar los paquetes al transportista de Correos de Bolivia con su hoja de ruta.",
         ["El sistema genera la guía de remisión con el número de valija asignado.",
          "Las órdenes cambian su estado a 'En Tránsito' y se notifica al coleccionista.",
          "Se exporta la planilla de despacho en formato PDF/Excel para firma de entrega."], "Alta", "5 pts"),
        ("HU-12", "Revalorización de Piezas y Registro de Plusvalía", "Administrador Filatélico",
         "Actualizar el precio comercial de catálogo de un sello justificando técnicamente el motivo",
         "Reflejar la plusvalía histórica del patrimonio numismático con respaldo documental.",
         ["El sistema exige registrar el justificativo técnico (antigüedad, escasez, catálogo Scott).",
          "Se conserva el historial de precios anteriores y el porcentaje de revalorización.",
          "El cambio se registra automáticamente en la tabla de auditoría con firma del usuario."], "Media", "5 pts"),
        ("HU-13", "Emisión de Tokens de API para Vitrinas Satélites", "Super Administrador",
         "Generar tokens de acceso satélite encriptados para plataformas como Correos Market",
         "Interoperar de forma segura sin exponer credenciales ni la base de datos principal.",
         ["El token se encripta mediante AES-256-CBC y se almacena en base de datos.",
          "El sistema permite revocar el token en cualquier instante con efecto inmediato.",
          "Permite descargar la documentación en OpenAPI 3.0, Postman, Markdown y Word."], "Alta", "5 pts"),
        ("HU-14", "Gestión de Usuarios y Asignación de Roles RBAC", "Super Administrador",
         "Crear operadores institucionales y asignar roles y permisos granulares",
         "Asegurar que cada funcionario acceda únicamente a los módulos autorizados a su cargo.",
         ["La interfaz expone la matriz de roles: Super Admin, Filatélico, Bóveda y Despacho.",
          "Permite revocar permisos individuales sobre acciones críticas de modificación.",
          "Cualquier intento de acceso a rutas no autorizadas arroja HTTP 403 Forbidden."], "Alta", "5 pts")
    ]

    for idx, (code, title, role, quiero, para, criteria, prio, pts) in enumerate(user_stories):
        h_table = ["Campo", "Especificación de la Historia de Usuario"]
        crit_text = "\n".join([f"• {c}" for c in criteria])
        r_table = [
            ["Identificador / Código", f"{code}: {title}"],
            ["Rol / Actor", role],
            ["Descripción (Quiero)", quiero],
            ["Finalidad (Para)", para],
            ["Criterios de Aceptación", crit_text],
            ["Prioridad / Estimación", f"Prioridad {prio}  |  Estimación: {pts}"]
        ]
        add_table_custom(doc, f"Historia de Usuario {code} — {title}", h_table, r_table, [1.8, 4.7], table_num=7 + idx)

    # 2.6 Cronograma de desarrollo
    add_h2(doc, "2.6 Cronograma de desarrollo")
    add_p(doc, 
        "El desarrollo de Filatelia Bolivia se ejecutó siguiendo una metodología ágil adaptada, distribuida en seis fases "
        "iterativas a lo largo de un ciclo de 90 días calendario. Cada fase integró hitos de entrega y validación continua "
        "con los responsables de filatelia y sistemas de la AGBC:")

    headers_cron = ["Fase del Proyecto", "Periodo Estimado", "Hitos y Entregables Principales", "Responsable Técnico"]
    rows_cron = [
        ["Fase 1: Análisis y Planificación", "Días 1 a 18", "Levantamiento de requisitos, catálogo de sellos preliminar, actas y diagramas", "Equipo de Análisis & AGBC"],
        ["Fase 2: Arquitectura y Modelado BD", "Días 15 a 35", "Diseño relacional, DDL de migraciones, normalización y seguridad RBAC", "Arquitecto de Software"],
        ["Fase 3: Backend Laravel & APIs", "Días 30 a 55", "Controladores, middleware Sanctum, mesa de despacho, topografía bóveda y tokens", "Desarrollador Backend"],
        ["Fase 4: Frontend Next.js & Lupa 10x", "Días 45 a 70", "Catálogo reactivo, visor Canvas 10x, carrito, checkout, paneles administrativos", "Desarrollador Frontend"],
        ["Fase 5: Integración Bóveda y Logística", "Días 60 a 80", "Flujo forzado de papel glassine, valijas, vitrina satélite y telemetría Zero-PII", "Equipo Full-Stack"],
        ["Fase 6: QA, Seguridad y Despliegue", "Días 75 a 90", "Pruebas de caja negra, hardening Nginx, SSL Let's Encrypt, pase a producción", "Líder de Proyecto / QA"]
    ]
    add_table_custom(doc, "Cronograma y fases de desarrollo del proyecto", headers_cron, rows_cron, [1.8, 1.2, 2.3, 1.2], table_num=21)

    # Gantt Figure
    gantt_img = os.path.join(DIAGRAMS_DIR, "diagrama_gantt.png")
    add_figure_image(doc, gantt_img, "Diagrama de Gantt del Cronograma de Desarrollo de Filatelia Bolivia", fig_num=2, width_inch=6.0)

print("doc_content_cap2 ready.")
