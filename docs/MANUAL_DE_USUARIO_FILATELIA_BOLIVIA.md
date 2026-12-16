# MANUAL DE USUARIO
# SISTEMA FILATELIA BOLIVIA — “FILATELIA2”
### AGENCIA BOLIVIANA DE CORREOS (AGBC)

**Desarrollado por:** Leonardo Doria Medina Ochoa — Auxiliar I de Sistemas / Desarrollador  
**Área:** Área de Sistemas e Infraestructura Tecnológica — AGBC  
**Repositorio Oficial:** https://github.com/JHFVM-DEV/filatelia-agbc.git  
**Lugar y Fecha:** La Paz - Bolivia, Gestión 2026  

---

## TABLA DE CONTENIDO

### SECCIÓN I: PORTAL DEL COLECCIONISTA (INTERFAZ PÚBLICA)
* **Paso 1 – Acceso Principal al Ecosistema Filatélico** (`http://localhost:3000` o `https://filatelia.agbc.gob.bo`)
* **Paso 2 – Exploración y Filtrado Inteligente del Catálogo** (`/catalogo`)
* **Paso 3 – Ficha Técnica y Peritaje Visual con Visor Lupa 10x** (`/catalogo/[slug]`)
* **Paso 4 – Gestión del Carrito de Compras y Verificación en Bóveda** (`/catalogo` y bandeja lateral)
* **Paso 5 – Proceso de Checkout, Envío Nacional y Confirmación de Pedido** (Modal de pago)
* **Paso 6 – Seguimiento Público de Envíos (Tracking Postal AGBC)** (`/catalogo` y barra de seguimiento)
* **Paso 6 – Peritaje, Certificación y Guía de Autenticidad** (`/certificacion`)
* **Paso 7 – Registro de Nuevos Coleccionistas e Inicio de Sesión** (`/registro` o Google OAuth)
* **Paso 8 – Panel de Perfil, Direcciones y Lista de Deseos (Wishlist)** (`/profile`)
* **Paso 8 – Historia Postal, Patrimonio Cultural y Difusión** (`/historia`)

### SECCIÓN II: SUITE DEL PANEL ADMINISTRATIVO (BÓVEDA, LOGÍSTICA Y CONTROL)
* **Paso 9 – Acceso Seguro al Panel Administrativo y Roles Institucionales** (`/admin`)
* **Paso 10 – Cuadro de Mando (Dashboard Ejecutivo) y Estadísticas** (`/admin`)
* **Paso 11 – Módulo de Gestión de Pedidos y Validación de Pagos** (`/admin/pedidos`)
* **Paso 12 – Curaduría del Catálogo Maestro y Edición de Piezas** (`/admin/piezas`)
* **Paso 13 – Módulo de Disponibilidad Comercial de Compra** (`/admin/disponibilidad`)
* **Paso 14 – Administración de Categorías Filatélicas Oficiales** (`/admin/categorias`)
* **Paso 15 – Módulo de Emisiones Conmemorativas y Decretos Supremos** (`/admin/emisiones`)
* **Paso 16 – Módulo de Bóveda, Inventario y Asignación Topográfica** (`/admin/inventario`)
* **Paso 17 – Mesa de Despacho y Protocolo de Empaque en Papel Glassine** (`/admin/mesa-despacho`)
* **Paso 18 – Control de Envíos, Valijas Postales y Despacho a Regionales** (`/admin/despacho`)
* **Paso 19 – Módulo de Revalorizaciones Filatélicas y Plusvalía de Bóveda** (`/admin/piezas`)
* **Paso 20 – Bitácora de Auditoría Integral (Audit Logs)** (`/admin/logs` y `/admin/audit-logs`)
* **Paso 21 – Cuadro de Mando de Telemetría y Métricas Web (DNT / GPC)** (`/admin/metricas`)
* **Paso 22 – Curaduría de la Vitrina Correos Market (Portal Satélite)** (`/admin/vitrina-portal`)
* **Paso 23 – Gestión de Tokens API y Exportación OpenAPI / Postman** (`/admin/api-keys`)
* **Paso 24 – Administración de Usuarios, Roles, Monitoreo Pulse y Rótulos QR** (`/admin/users`, `/admin/roles-permisos`, `/admin/pulse`, `/admin/fichas-almacen`)

---

# SECCIÓN I: PORTAL DEL COLECCIONISTA (INTERFAZ PÚBLICA)

### Paso 1 – Acceso Principal al Ecosistema Filatélico
* **Ruta de Acceso:** `http://localhost:3000` (desarrollo) o `https://filatelia.agbc.gob.bo` (producción)
* **Roles Autorizados:** Público General, Coleccionistas, Clientes Institucionales.

Al ingresar al portal desde cualquier navegador web moderno, el usuario es recibido por la portada institucional oficial de Filatelia Bolivia. En esta pantalla se visualizan:
1. El carrusel interactivo de sellos patrios y emisiones conmemorativas.
2. La botonera dinámica de categorías oficiales (Historia, Efemérides, Flora y Fauna, etc.).
3. Las cuatro piezas de la **Vitrina Postal**, seleccionadas por el equipo de curaduría.
4. Accesos directos a la historia numismática de Bolivia, guías de coleccionismo y preguntas frecuentes.
5. La barra de navegación superior con buscador predictivo y acceso al carrito.

![Paso 1: Portada principal oficial](screenshots/01_portada.png)

> [!TIP]
> La interfaz es 100% responsiva (mobile-first), permitiendo la navegación en teléfonos móviles, tabletas y computadoras de escritorio.
> La interfaz es 100% responsiva (mobile-first), permitiendo la navegación fluida en teléfonos móviles, tabletas y computadoras de escritorio.

---

### Paso 2 – Exploración y Filtrado Inteligente del Catálogo
* **Ruta de Acceso:** `/catalogo`
* **Roles Autorizados:** Público General / Coleccionistas.

Al ingresar al Catálogo, el usuario visualiza la galería completa de sellos postales con sus precios oficiales en bolivianos (Bs.), año de emisión y condición de conservación. La barra de filtros permite:
* **Filtrar por Categoría:** Seleccione temáticas patrimoniales específicas.
* **Filtrar por Condición:** Sellos nuevos con goma original intacta (`MINT_NH`), con fijasellos leve (`MINT_LH`), matasellados (`USED`) o sobres primer día (`FDC`).
* **Filtrar por Rareza:** Común, Escaso, Raro, Muy Raro o Pieza de Museo.
* **Buscador de Texto Libre:** Localice piezas ingresando su nombre, código de catálogo Scott/Yvert o año.

![Paso 2: Galería del catálogo con filtros](screenshots/02_catalogo.png)

> [!NOTE]
> Cada interacción con los filtros actualiza la vista de inmediato y se registra de forma anónima en el motor de telemetría institucional, evaluando el interés del público.
> Cada interacción con los filtros actualiza la vista de inmediato y se registra de forma anónima en el motor de telemetría institucional, evaluando el interés del público sin vulnerar su privacidad.

---

### Paso 3 – Ficha Técnica y Peritaje Visual con Visor Lupa 10x
* **Ruta de Acceso:** `/catalogo/[slug]` (ejemplo: `/catalogo/sello-150-anos-primer-sello-postal-boliviano-2017`)
* **Ruta de Acceso:** `/catalogo/[slug]`
* **Roles Autorizados:** Público General, Peritos y Coleccionistas.

Al presionar sobre cualquier pieza del catálogo, se abre su Ficha Técnica Exhaustiva:
1. **Visor Macroscópico con Lupa 10x:** Al mover el cursor o deslizar el dedo sobre la pieza, se activa un aumento óptico digital de hasta 10 veces en HTML5 Canvas para examinar microimpresiones, filigranas y la trama del dentado.
2. **Selector Anverso / Reverso:** Permite alternar entre la imagen frontal del sello y la captura del reverso para verificar el estado de la goma original y ausencia de marcas.
3. **Especificaciones Fila-Técnicas:** Desglose del valor facial, dimensiones exactas (mm), tipo de papel (tizado, filigrana sol), técnica de impresión (calcografía/offset), decreto supremo de respaldo y reseña histórica.
3. **Especificaciones Fila-Técnicas:** Desglose del valor facial, dimensiones exactas (mm), tipo de papel, técnica de impresión (calcografía/offset), decreto supremo de respaldo y reseña histórica.

![Paso 3: Ficha técnica con visor microscópico Lupa 10x](screenshots/03_ficha_tecnica.png)

---

### Paso 4 – Gestión del Carrito de Compras y Verificación en Bóveda
* **Ruta de Acceso:** Ficha técnica y Carrito Lateral Flotante
* **Roles Autorizados:** Público General / Clientes.

1. En la ficha técnica, el usuario define la cantidad de unidades deseadas y presiona «Añadir al Carrito».
2. El sistema valida en tiempo real las existencias en la Bóveda de Correos de Bolivia. Si el stock es cero, la pieza muestra la etiqueta **«AGOTADO»** y bloquea la adición.
3. El carrito lateral flotante permite revisar la selección, modificar cantidades, eliminar ítems y verificar el subtotal antes de proceder a la liquidación.

---

### Paso 5 – Proceso de Checkout, Envío Nacional y Confirmación de Pedido
* **Ruta de Acceso:** Modal de Checkout
* **Roles Autorizados:** Coleccionistas (Registrados o Invitados).

Al pulsar «Iniciar Compra», el comprador introduce la información requerida:
* **Datos del Destinatario:** Nombre completo, correo y teléfono celular.
* **Dirección de Envío:** Departamento (cobertura en los 9 departamentos de Bolivia), ciudad y domicilio exacto.
* **Método de Pago:** Pago seguro mediante Código QR, Transferencia Bancaria institucional o Recojo en Bóveda Central.
* **Confirmación Atómica:** Al presionar «Confirmar Pedido», el backend procesa la transacción atómica en PostgreSQL, reserva el stock físico, genera el identificador único (ej: `ORD-2026-1045`) y establece el estado en `PENDING`.

> [!IMPORTANT]
> La reserva de existencias se procesa bajo nivel de aislamiento ACID en PostgreSQL, asegurando que dos clientes simultáneos no puedan adquirir la misma pieza única.

---

### Paso 6 – Seguimiento Público de Envíos (Tracking Postal AGBC)
* **Ruta de Acceso:** Barra de seguimiento en `/catalogo` o pie de página
* **Roles Autorizados:** Cualquier usuario con su código de orden.
### Paso 6 – Peritaje, Certificación y Guía de Autenticidad
* **Ruta de Acceso:** `/certificacion`
* **Roles Autorizados:** Público General / Coleccionistas.

Permite consultar la línea de tiempo oficial de la encomienda filatélica:
`PENDING (Pendiente de Pago)` $\rightarrow$ `PAYMENT_VERIFIED (Pago Confirmado)` $\rightarrow$ `VAULT_PREPARATION (Extracción de Bóveda)` $\rightarrow$ `PACKED_GLASSINE (Protegido en Papel Glassine)` $\rightarrow$ `SHIPPED (En Camino con Guía Postal)` $\rightarrow$ `DELIVERED (Entregado al Coleccionista)`.
El módulo de certificación brinda a los usuarios toda la documentación técnica e institucional sobre los protocolos de peritaje numismático y filatélico aplicados por la Agencia Boliviana de Correos. Explica la metodología de autenticación de goma original (MINT), conservación física y verificación de emisión conforme a los Decretos Supremos del Estado.

![Paso 6: Módulo institucional de certificación](screenshots/05_certificacion.png)

---

### Paso 7 – Registro de Nuevos Coleccionistas e Inicio de Sesión
* **Ruta de Acceso:** `/registro` y ventana modal de acceso
* **Roles Autorizados:** Nuevos usuarios y clientes habituales.

Permite registrarse mediante correo electrónico y contraseña o mediante autenticación en un clic con **Google OAuth**, almacenando datos de contacto y domicilio para agilizar compras recurrentes.

![Paso 7: Registro oficial de usuarios](screenshots/06_registro.png)

---

### Paso 8 – Panel de Perfil, Direcciones y Lista de Deseos (Wishlist)
* **Ruta de Acceso:** `/profile`
* **Roles Autorizados:** Cliente autenticado.
### Paso 8 – Historia Postal, Patrimonio Cultural y Difusión
* **Ruta de Acceso:** `/historia`
* **Roles Autorizados:** Público General / Investigadores / Estudiantes.

El coleccionista puede:
* Actualizar sus datos de contacto y direcciones postales.
* Consultar el histórico completo de sus compras y estados de entrega.
* Administrar su **Lista de Deseos (Wishlist)** para guardar piezas raras o de museo que desee seguir en futuras emisiones.
Sección dedicada a la preservación y divulgación de la memoria postal de Bolivia. Resume la evolución histórica del correo desde los chasquis prehispánicos, las primeras emisiones del Cóndor de 1867, hasta las emisiones del Bicentenario de la República.

![Paso 8: Módulo de historia postal y patrimonio](screenshots/04_historia.png)

---

# SECCIÓN II: SUITE DEL PANEL ADMINISTRATIVO (BÓVEDA, LOGÍSTICA Y CONTROL)

### Paso 9 – Acceso Seguro al Panel Administrativo y Roles Institucionales
* **Ruta de Acceso:** `/admin` o `/admin/login`
* **Roles Autorizados:** `SUPER_ADMIN` y `ADMIN_PRODUCTOS_ALMACEN`.

El ingreso requiere credenciales autorizadas gestionadas bajo roles Spatie:
* **Super Administrador (`admin@filatelia.bo`):** Control pleno de auditoría, revalorizaciones, usuarios, permisos, telemetría y llaves API.
* **Encargado de Bóveda (`almacen@filatelia.bo`):** Gestión de piezas, existencias en almacén, disponibilidad comercial y mesa de despacho en glassine.
* **Cliente (`coleccionista@filatelia.bo`):** Denegado automáticamente ante cualquier ruta administrativa (Error 403 Forbidden).

---

### Paso 10 – Cuadro de Mando (Dashboard Ejecutivo) y Estadísticas
* **Ruta de Acceso:** `/admin`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Presenta tarjetas con indicadores en tiempo real:
* Recaudación global acumulada en bolivianos (Bs.).
* Órdenes pendientes por verificar pago o despachar.
* Total de piezas catalogadas y valor patrimonial del inventario en custodia.
* Gráfico de pedidos recientes y accesos rápidos a módulos críticos.

![Paso 10: Dashboard central administrativo](screenshots/07_admin_dashboard.png)

---

### Paso 11 – Módulo de Gestión de Pedidos y Validación de Pagos
* **Ruta de Acceso:** `/admin/pedidos`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Permite inspeccionar cada orden de compra:
1. Filtrar por estado (`PENDING`, `PAYMENT_VERIFIED`, etc.) y departamento de destino.
2. Verificar el comprobante de transferencia bancaria o código QR.
3. Actualizar el estado de la orden a `PAYMENT_VERIFIED` para autorizar la preparación física de la pieza, o cancelar la orden restituyendo el stock en bóveda.

![Paso 11: Control de órdenes de compra](screenshots/08_admin_pedidos.png)

---

### Paso 12 – Curaduría del Catálogo Maestro y Edición de Piezas
* **Ruta de Acceso:** `/admin/piezas`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Permite registrar nuevos sellos o editar los existentes:
* Cargar datos numismáticos: código de catálogo, valor facial, precio comercial, categoría, año, rareza, dentado, papel y tiraje.
* Subir imágenes oficiales en alta resolución (anverso y reverso, hasta 2 MB en WebP, PNG o JPG).
* La edición actualiza de inmediato la caché pública de Laravel, sincronizando la lista del catálogo y las fichas técnicas.

![Paso 12: Catálogo maestro de piezas](screenshots/09_admin_piezas.png)

---

### Paso 13 – Módulo de Disponibilidad Comercial de Compra
* **Ruta de Acceso:** `/admin/disponibilidad`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Herramienta para regular la venta pública sin ocultar el contenido educativo:
* Conmutadores individuales para habilitar o deshabilitar la compra de cada pieza.
* Acciones masivas sobre selecciones múltiples.
* Botón de «Habilitar Todo» o «Deshabilitar Todo» con confirmación de seguridad para cierres de balance o inventario en bóveda.

![Paso 13: Disponibilidad de compra y habilitación masiva](screenshots/10_admin_disponibilidad.png)

---

### Paso 14 – Administración de Categorías Filatélicas Oficiales
* **Ruta de Acceso:** `/admin/categorias`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Permite dar de alta nuevas temáticas, reordenar las categorías que se muestran en el catálogo y la portada, y actualizar descripciones. Las categorías con sellos asociados están protegidas contra eliminación accidental.
Permite crear nuevas temáticas de colección, editar descripciones, slugs y el orden de aparición en el catálogo público y la portada. Laravel invalida de forma inmediata la caché pública ante cualquier cambio.

![Paso 14: Gestión de categorías filatélicas](screenshots/11_admin_categorias.png)

---

### Paso 15 – Módulo de Emisiones Conmemorativas y Decretos Supremos
* **Ruta de Acceso:** `/admin/emisiones`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Permite catalogar las emisiones históricas respaldadas por el Estado Boliviano, vinculando el número de Decreto Supremo o Resolución Ministerial, la fecha oficial de lanzamiento y el tiraje autorizado.

![Paso 15: Catálogo de emisiones conmemorativas](screenshots/12_admin_emisiones.png)

---

### Paso 16 – Módulo de Bóveda, Inventario y Asignación Topográfica
* **Ruta de Acceso:** `/admin/inventario`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Control riguroso de la ubicación física de las piezas en custodia:
* Asignación por Sala (ej: Bóveda Central A), Armario Ignífugo, Gaveta de Seguridad, Álbum y Sobre.
* Kardex transaccional: cada ajuste manual de existencias exige indicar la cantidad, el motivo y el usuario responsable, reflejándose en la tabla `inventory_movements`.

![Paso 16: Inventario centralizado con asignación topográfica](screenshots/13_admin_inventario.png)

---

### Paso 17 – Mesa de Despacho y Protocolo de Empaque en Papel Glassine
* **Ruta de Acceso:** `/admin/mesa-despacho`
* **Roles Autorizados:** Encargado de Almacén / Despacho.

Al verificarse el pago de un pedido, este pasa a la mesa de despacho:
1. El operario ubica la pieza en bóveda según su topografía.
2. Realiza la inspección de conservación y empaca la pieza en una **camisa protectora de papel glassine neutro libre de ácido**.
3. Presiona «Confirmar Empaque en Glassine», avanzando el pedido a `PACKED_GLASSINE` con constancia digital.

![Paso 17: Mesa de despacho y confirmación de empaque glassine](screenshots/14_admin_mesa_despacho.png)

---

### Paso 18 – Control de Envíos, Valijas Postales y Despacho a Regionales
* **Ruta de Acceso:** `/admin/despacho`
* **Roles Autorizados:** Encargado de Almacén / Despacho.

Asigna la guía de mensajería oficial de Correos de Bolivia:
* Se registra el código de seguimiento nacional (ej: `CP-BO-89234`).
* Se imprime la hoja de ruta y la valija se entrega a la unidad de transporte postal con destino a la regional correspondiente, pasando al estado `SHIPPED`.

![Paso 18: Despacho postal y asignación de guías](screenshots/15_admin_despacho.png)

---

### Paso 19 – Módulo de Revalorizaciones Filatélicas y Plusvalía de Bóveda
* **Ruta de Acceso:** `/admin/piezas` (Acción «Revalorizar»)
* **Roles Autorizados:** Exclusivo Super Administrador.

Permite reajustar los precios comerciales de las piezas en función de cotizaciones de catálogos internacionales (Scott, Yvert et Tellier) o peritajes numismáticos:
* El sistema calcula de forma automática la **ganancia patrimonial en bóveda** (`vault_gain` = incremento unitario $\times$ existencias en stock).
* Se almacena el historial en `price_revaluations` para auditorías contables del Estado.

---

### Paso 20 – Bitácora de Auditoría Integral (Audit Logs)
* **Ruta de Acceso:** `/admin/logs` y `/admin/audit-logs`
* **Roles Autorizados:** Exclusivo Super Administrador.

Registro inmutable de trazabilidad que documenta: fecha y hora exacta, funcionario, rol, acción ejecutada, entidad modificada, valores anteriores y nuevos, dirección IP y navegador utilizado.

![Paso 20: Bitácora inmutable de auditoría](screenshots/16_admin_logs.png)

---

### Paso 21 – Cuadro de Mando de Telemetría y Métricas Web (DNT / GPC)
* **Ruta de Acceso:** `/admin/metricas`
* **Roles Autorizados:** Super Administrador y usuarios con permiso de Reportes.

Métricas en tiempo real actualizadas cada 30 segundos:
* Visitas únicas, páginas vistas y duración estimada de navegación.
* Ranking de los diez sellos y categorías más consultadas.
* Embudo de conversión de visitas casuales a pedidos formalizados.
* Respeto estricto a las directivas `Do Not Track` (DNT) y navegación privada.

![Paso 21: Métricas web y embudo de conversión](screenshots/17_admin_metricas.png)

---

### Paso 22 – Curaduría de la Vitrina Correos Market (Portal Satélite)
* **Ruta de Acceso:** `/admin/vitrina-portal`
* **Roles Autorizados:** Super Administrador y Encargado de Almacén.

Permite seleccionar y ordenar las cuatro piezas postales que se publican en el portal externo satélite de Correos de Bolivia (`/api/external/showcase`), asignándoles distintivos institucionales como *«COLECCIÓN OFICIAL»* o *«PATRIMONIO CULTURAL»*.

![Paso 22: Vitrina Correos Market](screenshots/18_admin_vitrina.png)

---

### Paso 23 – Gestión de Tokens API y Exportación OpenAPI / Postman
* **Ruta de Acceso:** `/admin/api-keys`
* **Roles Autorizados:** Exclusivo Super Administrador.

Permite emitir credenciales Bearer encriptadas para interoperabilidad institucional. Dispone de botones para exportar la especificación técnica en:
* **OpenAPI 3.0 (Swagger JSON)**
* **Colección Postman v2.1**
* **Documentación técnica en Markdown y Word**
Permite emitir credenciales Bearer encriptadas para interoperabilidad institucional. Dispone de botones para exportar la especificación técnica en OpenAPI 3.0 (Swagger), Postman v2.1, Markdown y Word.

![Paso 23: Administración de tokens API y exportación OpenAPI](screenshots/19_admin_api_keys.png)

---

### Paso 24 – Administración de Usuarios, Roles, Monitoreo Pulse y Rótulos QR
* **Rutas:** `/admin/users`, `/admin/roles-permisos`, `/admin/pulse`, `/admin/fichas-almacen`
* **Roles Autorizados:** Super Administrador y Encargado de Bóveda.

* **Usuarios y Permisos:** Alta de funcionarios y configuración de privilegios Spatie.
* **Monitoreo Pulse:** Estado de salud del servidor (CPU, memoria, latencia de base de datos y colas).
* **Rótulos QR de Bóveda:** Generación de etiquetas imprimibles con código QR para adherir a los sobres físicos de custodia, permitiendo abrir la ficha digital desde cualquier dispositivo móvil.
1. **Gestión de Usuarios:** Alta de funcionarios y credenciales de acceso.  
   ![Paso 24.1: Usuarios institucionales](screenshots/20_admin_users.png)

2. **Roles y Permisos:** Matriz de control de acceso Spatie.  
   ![Paso 24.2: Roles y permisos](screenshots/21_admin_roles_permisos.png)

3. **Monitoreo Pulse:** Estado de salud del servidor y base de datos.  
   ![Paso 24.3: Monitoreo Pulse](screenshots/22_admin_pulse.png)

4. **Rótulos QR de Bóveda:** Fichas imprimibles con código QR para identificación física en bóveda.  
   ![Paso 24.4: Rótulos QR para bóveda](screenshots/23_admin_fichas_almacen.png)

---

**Agencia Boliviana de Correos (AGBC) — Gestión 2026**  
*Edificio Centro de Comunicaciones, Av. Mariscal Santa Cruz esq. Oruro, La Paz - Bolivia*  
