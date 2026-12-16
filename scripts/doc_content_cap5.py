import os
from doc_common import (
    add_h1, add_h2, add_h3, add_p, add_bullet, add_callout,
    add_table_custom
)

def render_capitulo_5(doc):
    add_h1(doc, "CAPÍTULO 5 — PRUEBAS Y CALIDAD")
    
    # 5.1 Plan de pruebas
    add_h2(doc, "5.1 Plan de pruebas")
    add_p(doc, 
        "El plan de aseguramiento de calidad (QA) de Filatelia Bolivia define la metodología, las fases y los criterios "
        "de aceptación aplicados para certificar que la plataforma satisface rigurosamente los requerimientos funcionales "
        "y no funcionales establecidos por la Agencia Boliviana de Correos. La estrategia contempló cinco niveles de prueba:")

    add_bullet(doc, "Validación de modelos Eloquent, cálculos de subtotales, reglas de descuento y generación de códigos unívocos.", bold_prefix="1. Pruebas Unitarias (Backend PHPUnit): ")
    add_bullet(doc, "Verificación de la comunicación síncrona entre el cliente Next.js, el proxy inverso, la API RESTful Laravel y el motor PostgreSQL.", bold_prefix="2. Pruebas de Integración (End-to-End): ")
    add_bullet(doc, "Comprobación exhaustiva de los flujos de usuario desde la perspectiva de caja negra, simulando el comportamiento real de coleccionistas y operadores.", bold_prefix="3. Pruebas Funcionales (Caja Negra): ")
    add_bullet(doc, "Evaluación de defensas contra vectores de ataque del OWASP Top 10 (inyecciones SQL, XSS, CSRF, fijación de sesión y escalación de privilegios RBAC).", bold_prefix="4. Pruebas de Seguridad y Penetración: ")
    add_bullet(doc, "Simulación de concurrencia sobre la canasta de compras para validar el bloqueo atómico transaccional de piezas de stock limitado.", bold_prefix="5. Pruebas de Concurrencia y Carga: ")

    # 5.2 Pruebas funcionales (caja negra)
    add_h2(doc, "5.2 Pruebas funcionales (caja negra)")
    add_p(doc, 
        "A continuación, se detalla la matriz de casos de prueba (CP) ejecutados durante la fase de homologación técnica, "
        "documentando las precondiciones, pasos, resultados esperados y el dictamen final de aprobación:")

    headers_cp = ["Caso", "Módulo", "Precondición y Pasos de Ejecución", "Resultado Esperado", "Estado"]
    rows_cp = [
        ["CP-01", "Auth", "Prec: Usuario registrado en BD.\n1. Ingresar credenciales válidas en /login.\n2. Clic en 'Iniciar Sesión'.", "Emite token Sanctum, persiste cookie y redirige según rol.", "APROBADO"],
        ["CP-02", "Auth", "Prec: Navegador sin sesión.\n1. Clic en 'Continuar con Google' en /login.\n2. Autorizar en ventana emergente.", "Valida ID Token con API Google y autentica al coleccionista.", "APROBADO"],
        ["CP-03", "Auth", "Prec: Navegador con sesión activa.\n1. Clic en 'Cerrar Sesión' en menú superior.", "Revoca token en BD, elimina cookies y redirige al inicio.", "APROBADO"],
        ["CP-04", "Catálogo", "Prec: Base de datos con sellos activos.\n1. Seleccionar categoría 'Bicentenario' en /catalogo.", "Filtra reactivamente mostrando únicamente sellos del Bicentenario.", "APROBADO"],
        ["CP-05", "Catálogo", "Prec: Piezas con diferentes valores.\n1. Ajustar deslizador de precio a máx. 50 Bs.", "Actualiza la grilla descartando piezas con precio superior.", "APROBADO"],
        ["CP-06", "Peritaje", "Prec: Pieza con imagen HD.\n1. Abrir /catalogo/sello-maritimo.\n2. Desplazar cursor sobre el visor.", "Activa lupa Canvas 10x magnificando detalles de calcografía.", "APROBADO"],
        ["CP-07", "Peritaje", "Prec: Ficha técnica con reverso cargado.\n1. Clic en botón 'Ver Reverso'.", "Conmuta la visualización al reverso permitiendo examinar goma.", "APROBADO"],
        ["CP-08", "Carrito", "Prec: Sello con stock disponible = 5.\n1. Clic en 'Añadir al Carrito' 2 veces.", "El contador del carrito refleja 2 items y actualiza el subtotal.", "APROBADO"],
        ["CP-09", "Carrito", "Prec: Sello con stock = 1.\n1. Intentar agregar 2 unidades al carrito.", "El sistema muestra alerta de stock insuficiente y limita a 1.", "APROBADO"],
        ["CP-10", "Checkout", "Prec: Carrito con items y sesión activa.\n1. Completar checkout y confirmar orden.", "Genera orden 'pendiente', tracking_code y reserva stock atómico.", "APROBADO"],
        ["CP-11", "Tracking", "Prec: Orden registrada con código TRK-123.\n1. Ingresar código en /seguimiento.", "Muestra línea de tiempo de la valija postal con fecha y hora.", "APROBADO"],
        ["CP-12", "Admin", "Prec: Usuario con rol 'Coleccionista'.\n1. Intentar navegar a /admin/pedidos.", "El middleware bloquea acceso arrojando HTTP 403 Forbidden.", "APROBADO"],
        ["CP-13", "Admin", "Prec: Usuario 'Super Admin'.\n1. Ingresar a /admin.\n2. Observar KPIs.", "Renderiza tarjetas con total recaudado, pedidos y piezas activas.", "APROBADO"],
        ["CP-14", "Pedidos", "Prec: Orden en estado 'pendiente'.\n1. En /admin/pedidos clic en 'Marcar Pagado'.", "Transiciona estado a 'pagado' y la envía a cola de despacho.", "APROBADO"],
        ["CP-15", "Piezas", "Prec: Rol Filatélico autenticado.\n1. Crear nuevo sello con formulario completo.", "Persiste registro en tabla products y almacena imágenes HD.", "APROBADO"],
        ["CP-16", "Disponibilidad", "Prec: Pieza con venta activa.\n1. Alternar switch a 'No disponible' en /admin/disponibilidad.", "La pieza cambia a 'Solo Exhibición' en catálogo público.", "APROBADO"],
        ["CP-17", "Categorías", "Prec: Categoría existente.\n1. Modificar nombre y descripción.", "Actualiza registro y mantiene la consistencia del slug canónico.", "APROBADO"],
        ["CP-18", "Bóveda", "Prec: Rol Encargado de Bóveda.\n1. Asignar 'Armario B, Gaveta 3' a pieza.", "Persiste ubicación topográfica exacta para picking en almacén.", "APROBADO"],
        ["CP-19", "Ajuste Stock", "Prec: Pieza con stock 10.\n1. Registrar merma de 1 con justificación.", "Descuenta stock a 9 y asienta evento en bitácora de auditoría.", "APROBADO"],
        ["CP-20", "Mesa Despacho", "Prec: Orden pagada en cola.\n1. Intentar despachar sin marcar 'Glassine'.", "El sistema bloquea la acción exigiendo certificar empaque.", "APROBADO"],
        ["CP-21", "Mesa Despacho", "Prec: Orden con empaque glassine marcado.\n1. Clic en 'Confirmar Despacho a Valija'.", "Genera guía de valija postal y transiciona estado a 'En Tránsito'.", "APROBADO"],
        ["CP-22", "Revalorización", "Prec: Sello clásico valor 100 Bs.\n1. Revaluar a 150 Bs con acta técnica.", "Actualiza precio y asienta registro histórico en revaluations.", "APROBADO"],
        ["CP-23", "API Tokens", "Prec: Super Admin autenticado.\n1. Generar token satélite para Correos Market.", "Cifra token con AES-256-CBC y expone llave efímera.", "APROBADO"],
        ["CP-24", "Export Contrato", "Prec: En módulo de Tokens.\n1. Clic en 'Exportar OpenAPI 3.0'.", "Descarga archivo JSON/YAML con la especificación completa.", "APROBADO"],
        ["CP-25", "Telemetría", "Prec: Navegación anónima.\n1. Abrir catálogo y ficha.\n2. Revisar /admin/metricas.", "Registra eventos con IP/sesión anonimizada mediante APP_KEY.", "APROBADO"]
    ]
    add_table_custom(doc, "Matriz de Pruebas Funcionales de Caja Negra (CP-01 a CP-25)", headers_cp, rows_cp, [0.7, 1.0, 2.5, 1.6, 0.7], table_num=26)

    # 5.3 Pruebas de integración
    add_h2(doc, "5.3 Pruebas de integración")
    add_p(doc, 
        "Las pruebas de integración validaron la interoperabilidad fluida entre módulos desacoplados:")
    add_bullet(doc, "Se verificó que la sesión iniciada en Next.js propague transparentemente la cookie de sesión hacia Laravel Sanctum, manteniendo la autorización en todas las peticiones asíncronas.", bold_prefix="• Flujo de Autenticación y Persistencia de Sesión: ")
    add_bullet(doc, "Se ejecutó una compra simultánea de dos usuarios sobre la última unidad disponible de un sello clásico. La transacción de base de datos (`DB::transaction`) bloqueó la fila (`FOR UPDATE`), permitiendo la compra al primer usuario y notificando stock agotado al segundo, sin generar existencias negativas.", bold_prefix="• Flujo Transaccional de Concurrencia en Bóveda: ")
    add_bullet(doc, "Se verificó que el cambio de estado de una orden a 'pagado' la incorpore de inmediato en la cola de la Mesa de Despacho, y que la posterior certificación de sobre glassine actualice el registro de despacho y la línea de tiempo de seguimiento público.", bold_prefix="• Flujo de Mesa de Despacho y Cadena de Custodia: ")
    add_bullet(doc, "Se consumió la ruta `/api/external/showcase` desde un cliente HTTP simulando a Correos Market con un Bearer Token válido. La API retornó la lista formateada con URLs absolutas hacia las imágenes maestras.", bold_prefix="• Flujo de Integración Satélite con Vitrina Externa: ")

    # 5.4 Errores comunes y soluciones
    add_h2(doc, "5.4 Errores comunes y soluciones")
    add_p(doc, 
        "Durante el proceso de implantación y pruebas operativas, se identificaron y documentaron incidentes técnicos "
        "recurrentes, estableciendo sus protocolos de diagnóstico y resolución:")

    headers_err = ["Incidente / Error Detectado", "Causa Raíz Identificada", "Diagnóstico Técnico", "Procedimiento de Solución Definitiva"]
    rows_err = [
        ["Error 404 al visualizar imágenes de sellos en catálogo",
         "Falta del enlace simbólico entre storage/app/public y public/storage.",
         "Las rutas web apuntan a /storage/... pero el enlace físico en el sistema de archivos no existe.",
         "Ejecutar `php artisan storage:link` en el backend y verificar permisos de lectura (chmod 755)."],
        ["Error 419 CSRF Token Mismatch en peticiones administrativas",
         "Desajuste entre SANCTUM_STATEFUL_DOMAINS y el dominio del cliente.",
         "Next.js envía peticiones desde un puerto o subdominio no declarado en la lista de confianza.",
         "Agregar el dominio y puerto exacto en SANCTUM_STATEFUL_DOMAINS dentro del archivo .env."],
        ["Error 403 Forbidden al ingresar a submódulos de la suite",
         "Falta de sincronización de permisos en la matriz RBAC de Spatie.",
         "El usuario posee un rol que no tiene asignado el permiso atómico para esa ruta.",
         "Ingresar con cuenta Super Admin a /admin/roles-permisos y marcar los permisos faltantes."],
        ["Fallo en compilación de Next.js por incompatibilidad React 19",
         "Uso de paquetes de interfaz no adaptados a React 19 Server Components.",
         "Error durante `npm run build` al resolver librerías de terceros desactualizadas.",
         "Actualizar dependencias a versiones compatibles y asegurar 'use client' en componentes interactivos."],
        ["Error de conexión a PostgreSQL (Connection Refused)",
         "El servicio PostgreSQL no está en ejecución o escucha solo en socket local.",
         "El backend arroja PDOException: could not connect to server.",
         "Verificar `systemctl status postgresql`, revisar pg_hba.conf y validar credenciales en .env."]
    ]
    add_table_custom(doc, "Matriz de Errores Comunes, Diagnóstico y Soluciones Técnicas", headers_err, rows_err, [1.5, 1.6, 1.6, 1.8], table_num=27)

    # 5.5 Seguridad del sistema
    add_h2(doc, "5.5 Seguridad del sistema")
    add_p(doc, 
        "La arquitectura de seguridad de Filatelia Bolivia fue estructurada bajo el principio de defensa en profundidad "
        "(Defense in Depth), abarcando múltiples capas de protección:")

    add_bullet(doc, "Las contraseñas de usuarios y operadores se almacenan mediante el algoritmo Argon2id con salt aleatorio individual, garantizando máxima resistencia ante ataques de fuerza bruta y diccionarios.", bold_prefix="• Autenticación Robusta y Hashing Criptográfico: ")
    add_bullet(doc, "Toda acción sobre el sistema se valida mediante la matriz de permisos de Spatie. Ningún usuario puede invocar endpoints de modificación sin contar con el permiso atómico expresamente asignado a su rol.", bold_prefix="• Control de Accesos Basado en Roles (RBAC): ")
    add_bullet(doc, "Los tokens emitidos para sistemas satélites se cifran en base de datos mediante el estándar militar AES-256-CBC, utilizando la clave de aplicación maestra (APP_KEY). Ante cualquier sospecha de compromiso, el Super Administrador puede revocar el token instantáneamente.", bold_prefix="• Cifrado de Tokens Satélites (AES-256-CBC): ")
    add_bullet(doc, "Todas las entradas de usuario se validan y sanitizan mediante Form Requests de Laravel y esquemas estrictos de TypeScript en cliente, neutralizando vectores de inyección SQL mediante sentencias preparadas PDO y ataques Cross-Site Scripting (XSS).", bold_prefix="• Sanitización y Prevención OWASP Top 10: ")
    add_bullet(doc, "El motor de telemetría anonimiza las direcciones IP y genera identificadores de sesión efímeros mediante funciones de hash basadas en la clave del servidor, descartando de plano cualquier dato personal identificable (PII) y respetando las directivas DNT y GPC.", bold_prefix="• Privacidad por Diseño (Zero-PII Telemetry): ")
    add_bullet(doc, "En producción, la plataforma opera exclusivamente bajo HTTPS con TLS v1.3 y directivas de seguridad estrictas configuradas en Nginx: HTTP Strict Transport Security (HSTS), X-Content-Type-Options: nosniff, X-Frame-Options: SAMEORIGIN y Content-Security-Policy (CSP).", bold_prefix="• Seguridad Perimetral, Proxy Inverso y TLS: ")

    # CONCLUSIONES
    add_h1(doc, "CONCLUSIONES")
    add_p(doc, 
        "1. La plataforma Filatelia Bolivia (Filatelia2) cumple a cabalidad los objetivos estratégicos establecidos "
        "por la Agencia Boliviana de Correos (AGBC), consolidando un ecosistema tecnológico moderno, robusto y soberano "
        "que rescata, preserva y proyecta el acervo cultural y numismático boliviano a nivel global.")
    add_p(doc, 
        "2. La adopción de una arquitectura desacoplada (Headless Architecture) conjugando Next.js 16 en el frontend "
        "y Laravel 12 en el backend demostró ser una solución arquitectónica idónea. Esta integración proporciona tiempos "
        "de respuesta sub-segundo, óptimo posicionamiento web para el catálogo público y total solidez transaccional "
        "para la administración interna de la bóveda central.")
    add_p(doc, 
        "3. La implementación del visor macroscópico en Canvas 10x representa una innovación tecnológica de alto impacto "
        "para la filatelia nacional. Permite a peritos y coleccionistas examinar con precisión microscópica filigranas, "
        "dentado y calcografía sin manipular físicamente las estampillas, salvaguardando la integridad física del patrimonio.")
    add_p(doc, 
        "4. La estandarización de la Mesa de Despacho con validación obligatoria de empaque en sobre protector de papel "
        "glassine neutro libre de ácido garantiza que las piezas de valor numismático conserven su condición 'Mint Never Hinged', "
        "eliminando los riesgos históricos de deterioro durante el transporte postal.")
    add_p(doc, 
        "5. El diseño de interoperabilidad segura mediante tokens encriptados y especificaciones OpenAPI 3.0 / Postman "
        "posiciona a Filatelia Bolivia como un nodo de servicios digitales capaz de abastecer sin fricción a vitrinas satélites "
        "como Correos Market y sistemas de museografía nacional.")

    # RECOMENDACIONES
    add_h1(doc, "RECOMENDACIONES")
    add_p(doc, 
        "I. Políticas de Respaldo Automatizado: Establecer rutinas programadas de copia de seguridad (backup) diario para "
        "la base de datos PostgreSQL y el almacenamiento de medios (`storage/app/public`), replicando los archivos en una "
        "unidad de almacenamiento secundaria aislada geográficamente.")
    add_p(doc, 
        "II. Rotación Periódica de Claves Criptográficas: Definir un protocolo institucional de rotación semestral para la "
        "clave maestra `APP_KEY`, contraseñas de servicio y tokens satélites de integración, aplicando procedimientos de "
        "recifrado controlado.")
    add_p(doc, 
        "III. Monitoreo Continuo con Laravel Pulse: Designar al personal de sistemas la supervisión periódica del panel "
        "de Pulse y visor de logs para detectar de forma temprana consultas lentas a base de datos, picos de tráfico o "
        "intentos no autorizados de acceso.")
    add_p(doc, 
        "IV. Incorporación de Pasarelas de Pago QR Locales: En futuras iteraciones, evaluar la integración de pasarelas "
        "de pago con código QR interoperable nacional (Simple QR / Banco Central de Bolivia) para automatizar la "
        "confirmación instantánea de pagos de coleccionistas locales.")
    add_p(doc, 
        "V. Certificación Digital en Blockchain / NFTs Filatélicos: Explorar la emisión de certificados de autenticidad "
        "digitales registrados en redes distribuidas para las piezas históricas más exclusivas del acervo postal boliviano.")

    # BIBLIOGRAFÍA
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

print("doc_content_cap5 ready.")
