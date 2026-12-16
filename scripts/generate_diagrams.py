import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs('docs/diagrams', exist_ok=True)

NAVY = '#0B3B60'
BLUE = '#20539A'
GOLD = '#D99B00'
LIGHT_BLUE = '#F0F4F8'
BG_COLOR = '#FFFFFF'
BORDER_COLOR = '#0B3B60'
TEXT_COLOR = '#1A202C'

def save_fig(fig, filename):
    path = os.path.join('docs/diagrams', filename)
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches='tight')
    plt.close(fig)
    print(f"Generated: {path}")

def draw_actor(ax, x, y, label):
    # Head
    circle = patches.Circle((x, y + 4), 2, facecolor='#FEF3C7', edgecolor=NAVY, linewidth=1.5)
    ax.add_patch(circle)
    # Body
    ax.plot([x, x], [y + 2, y - 3], color=NAVY, lw=2)
    # Arms
    ax.plot([x - 3, x + 3], [y + 0.5, y + 0.5], color=NAVY, lw=2)
    # Legs
    ax.plot([x, x - 2.5], [y - 3, y - 7], color=NAVY, lw=2)
    ax.plot([x, x + 2.5], [y - 3, y - 7], color=NAVY, lw=2)
    # Label
    ax.text(x, y - 10, label, ha='center', va='top', fontsize=8, fontweight='bold', color=NAVY)

def draw_usecase(ax, x, y, width, height, text):
    ellipse = patches.Ellipse((x, y), width, height, facecolor='#EFF6FF', edgecolor=BLUE, linewidth=1.5)
    ax.add_patch(ellipse)
    ax.text(x, y, text, ha='center', va='center', fontsize=7.5, color='#1E293B')

def draw_line(ax, x1, y1, x2, y2, label=None, dashed=False):
    style = '--' if dashed else '-'
    ax.plot([x1, x2], [y1, y2], color='#64748B', lw=1.2, linestyle=style)
    if label:
        mx, my = (x1 + x2)/2, (y1 + y2)/2
        ax.text(mx, my + 1.5, label, ha='center', va='bottom', fontsize=7, color='#64748B', style='italic')

# ================= 1. ARQUITECTURA =================
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "ARQUITECTURA GENERAL EN CAPAS — FILATELIA BOLIVIA (FILATELIA2)", ha='center', va='center', fontsize=11, fontweight='bold', color=NAVY)

r1 = patches.FancyBboxPatch((5, 78), 90, 14, boxstyle="round,pad=1", facecolor='#E0F2FE', edgecolor=NAVY, linewidth=1.5)
ax.add_patch(r1)
ax.text(8, 87, "CAPA 1: CLIENTE / PRESENTACIÓN (WEB & MÓVIL)", fontsize=8.5, fontweight='bold', color=NAVY)
ax.text(50, 82, "Portal del Coleccionista (Catálogo, Peritaje Lupa 10x, Carrito, Checkout, Seguimiento)\nSuite Administrativa SPA (Bóveda Topográfica, Mesa Despacho Glassine, Telemetría Zero-PII, RBAC)", ha='center', va='center', fontsize=7.5, color='#1E293B')

ax.annotate('', xy=(50, 72), xytext=(50, 78), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.8))

r2 = patches.FancyBboxPatch((5, 54), 90, 17, boxstyle="round,pad=1", facecolor='#EFF6FF', edgecolor=BLUE, linewidth=1.5)
ax.add_patch(r2)
ax.text(8, 67, "CAPA 2: SERVIDOR NEXT.JS 16 & PROXY DE TRANSPORTE", fontsize=8.5, fontweight='bold', color=BLUE)
ax.text(50, 60, "React 19 Server Components & Client Hydration  |  Motor CSS Tailwind v4\nReverse Proxy (/api -> Backend Laravel)  |  Static Assets & Media Server (/storage)\nTelemetría Zero-PII en Cliente (site-activity.js con hash criptográfico APP_KEY)", ha='center', va='center', fontsize=7.5, color='#1E293B')

ax.annotate('', xy=(50, 48), xytext=(50, 54), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.8))

r3 = patches.FancyBboxPatch((5, 27), 90, 20, boxstyle="round,pad=1", facecolor='#FEF3C7', edgecolor=GOLD, linewidth=1.5)
ax.add_patch(r3)
ax.text(8, 43, "CAPA 3: BACKEND API RESTFUL (LARAVEL 12 & SANCTUM)", fontsize=8.5, fontweight='bold', color='#92400E')
ax.text(50, 35, "Enrutamiento API & Middleware de Autenticación Sanctum (Tokens Bearer & Cookies)\nControladores de Dominio: Catálogo, Pedidos, Bóveda Topográfica, Mesa Despacho Glassine\nControl de Acceso Basado en Roles (Spatie RBAC) & Auditoría Continua de Revalorizaciones\nExportador OpenAPI 3.0 / Postman v2.1 & Vitrina Satélite Institucional", ha='center', va='center', fontsize=7.5, color='#78350F')

ax.annotate('', xy=(50, 21), xytext=(50, 27), arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.8))

r4 = patches.FancyBboxPatch((5, 4), 90, 16, boxstyle="round,pad=1", facecolor='#F1F5F9', edgecolor='#475569', linewidth=1.5)
ax.add_patch(r4)
ax.text(8, 16, "CAPA 4: PERSISTENCIA, DATOS Y ALMACENAMIENTO DE MEDIOS", fontsize=8.5, fontweight='bold', color='#334155')
ax.text(50, 10, "Base de Datos Relacional PostgreSQL 16 / SQLite (Transacciones ACID, Claves Foráneas e Índices)\nAlmacenamiento Local de Imágenes de Alta Resolución de Sellos Postales (Anverso / Reverso)\nBitácora de Logs del Sistema & Registro Histórico de Telemetría", ha='center', va='center', fontsize=7.5, color='#1E293B')

save_fig(fig, 'diagrama_arquitectura.png')

# ================= 2. GANTT =================
fig, ax = plt.subplots(figsize=(10, 5), facecolor=BG_COLOR)
tasks = [
    "Fase 1: Análisis de Requisitos y Planificación",
    "Fase 2: Arquitectura y Modelado de Base de Datos",
    "Fase 3: Desarrollo Backend Laravel 12 & APIs",
    "Fase 4: Desarrollo Frontend Next.js & Lupa 10x",
    "Fase 5: Módulos de Bóveda y Mesa Glassine",
    "Fase 6: Pruebas Integradas, Seguridad y Despliegue"
]
start_days = [0, 15, 30, 45, 60, 75]
durations = [18, 20, 25, 25, 20, 15]
colors = [NAVY, BLUE, '#0284C7', GOLD, '#059669', '#4F46E5']

ax.set_ylim(-0.5, len(tasks) - 0.5); ax.set_xlim(0, 95)
ax.set_yticks(range(len(tasks))); ax.set_yticklabels(tasks, fontsize=8.5, fontweight='bold')
ax.invert_yaxis()
ax.set_xlabel("Días de Ejecución del Proyecto (Gestión 2026)", fontsize=9, fontweight='bold', color=NAVY)
ax.set_title("CRONOGRAMA DE DESARROLLO DEL PROYECTO (DIAGRAMA DE GANTT)", fontsize=11, fontweight='bold', color=NAVY, pad=12)

for i in range(len(tasks)):
    ax.barh(i, durations[i], left=start_days[i], height=0.55, color=colors[i], edgecolor='#1E293B', linewidth=1, alpha=0.9)
    ax.text(start_days[i] + durations[i]/2, i, f"{durations[i]} días", ha='center', va='center', color='white', fontweight='bold', fontsize=8)

ax.grid(axis='x', linestyle='--', alpha=0.5)
save_fig(fig, 'diagrama_gantt.png')

# ================= 3. CASOS DE USO: AUTENTICACIÓN Y USUARIOS =================
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE CASOS DE USO — AUTENTICACIÓN Y GESTIÓN DE ROLES (RBAC)", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

# Boundary box
box = patches.FancyBboxPatch((28, 5), 68, 86, boxstyle="round,pad=1", facecolor='#F8FAFC', edgecolor=BLUE, linewidth=1.5, linestyle='--')
ax.add_patch(box)
ax.text(62, 88, "Subsistema de Identidad y Control de Acceso", ha='center', fontsize=9, fontweight='bold', color=BLUE)

draw_actor(ax, 12, 75, "Coleccionista\n(Cliente)")
draw_actor(ax, 12, 25, "Super Admin /\nAdministrador")

draw_usecase(ax, 45, 78, 22, 9, "CU-01: Iniciar Sesión\n(Credenciales)")
draw_usecase(ax, 78, 78, 22, 9, "CU-02: Autenticación\nGoogle OAuth 2.0")
draw_usecase(ax, 45, 60, 22, 9, "CU-03: Registrarse como\nNuevo Coleccionista")
draw_usecase(ax, 78, 60, 22, 9, "CU-04: Recuperar\nContraseña por Email")
draw_usecase(ax, 45, 40, 22, 9, "CU-05: Consultar y\nActualizar Perfil")
draw_usecase(ax, 45, 22, 22, 9, "CU-06: Administrar\nUsuarios y Cuentas")
draw_usecase(ax, 78, 22, 22, 9, "CU-07: Configurar Roles\ny Permisos RBAC")
draw_usecase(ax, 62, 10, 22, 8, "CU-08: Auditar Accesos\ny Sesiones Activas")

# Connect Coleccionista
draw_line(ax, 16, 75, 34, 78)
draw_line(ax, 16, 75, 67, 78)
draw_line(ax, 16, 75, 34, 60)
draw_line(ax, 16, 75, 67, 60)
draw_line(ax, 16, 75, 34, 40)

# Connect Admin
draw_line(ax, 16, 25, 34, 78)
draw_line(ax, 16, 25, 34, 40)
draw_line(ax, 16, 25, 34, 22)
draw_line(ax, 16, 25, 67, 22)
draw_line(ax, 16, 25, 51, 10)

save_fig(fig, 'cu_autenticacion_usuarios.png')

# ================= 4. CASOS DE USO: CATÁLOGO Y PEDIDOS =================
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE CASOS DE USO — CATÁLOGO, PERITAJE 10X Y PEDIDOS", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

box = patches.FancyBboxPatch((28, 5), 68, 86, boxstyle="round,pad=1", facecolor='#F8FAFC', edgecolor=BLUE, linewidth=1.5, linestyle='--')
ax.add_patch(box)
ax.text(62, 88, "Subsistema de Catálogo Público y Comercialización", ha='center', fontsize=9, fontweight='bold', color=BLUE)

draw_actor(ax, 12, 65, "Coleccionista\n(Público)")
draw_actor(ax, 12, 20, "Admin Filatélico /\nOperador")

draw_usecase(ax, 46, 77, 22, 9, "CU-09: Explorar Catálogo\ny Filtrar Emisiones")
draw_usecase(ax, 78, 77, 22, 9, "CU-10: Peritaje Visual\ncon Lupa 10x")
draw_usecase(ax, 46, 60, 22, 9, "CU-11: Gestionar Carrito\ny Validar Existencias")
draw_usecase(ax, 78, 60, 22, 9, "CU-12: Realizar Checkout\ny Confirmar Pedido")
draw_usecase(ax, 46, 42, 22, 9, "CU-13: Rastrear Valija\npor Código Postal")
draw_usecase(ax, 78, 42, 22, 9, "CU-14: Administrar Piezas\ny Emisiones Postales")
draw_usecase(ax, 46, 22, 22, 9, "CU-15: Gestionar Pedidos\ny Validar Pagos")
draw_usecase(ax, 78, 22, 22, 9, "CU-16: Ajustar Cupos de\nDisponibilidad de Compra")

draw_line(ax, 16, 65, 35, 77)
draw_line(ax, 16, 65, 67, 77)
draw_line(ax, 16, 65, 35, 60)
draw_line(ax, 16, 65, 67, 60)
draw_line(ax, 16, 65, 35, 42)

draw_line(ax, 16, 20, 67, 42)
draw_line(ax, 16, 20, 35, 22)
draw_line(ax, 16, 20, 67, 22)

save_fig(fig, 'cu_catalogo_pedidos.png')

# ================= 5. CASOS DE USO: BÓVEDA Y DESPACHO =================
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE CASOS DE USO — BÓVEDA TOPOGRÁFICA Y MESA DE DESPACHO", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

box = patches.FancyBboxPatch((28, 5), 68, 86, boxstyle="round,pad=1", facecolor='#F8FAFC', edgecolor=BLUE, linewidth=1.5, linestyle='--')
ax.add_patch(box)
ax.text(62, 88, "Subsistema de Custodia Física en Bóveda y Logística Postal", ha='center', fontsize=9, fontweight='bold', color=BLUE)

draw_actor(ax, 12, 70, "Encargado de\nBóveda (Almacén)")
draw_actor(ax, 12, 25, "Operador de\nMesa de Despacho")

draw_usecase(ax, 46, 77, 23, 9, "CU-17: Asignar Ubicación\nTopográfica en Bóveda")
draw_usecase(ax, 78, 77, 22, 9, "CU-18: Registrar Ajuste\nde Stock y Movimientos")
draw_usecase(ax, 46, 58, 23, 9, "CU-19: Extracción Física\nde Pieza según Pedido")
draw_usecase(ax, 78, 58, 23, 9, "CU-20: Verificar Estado\nde Conservación Goma")
draw_usecase(ax, 46, 38, 23, 9, "CU-21: Empaque Protector\nen Papel Glassine")
draw_usecase(ax, 78, 38, 23, 9, "CU-22: Confirmar Despacho\nde Cola de Envíos")
draw_usecase(ax, 62, 18, 23, 9, "CU-23: Generar Valija y\nGuía de Tránsito Postal")

draw_line(ax, 16, 70, 34, 77)
draw_line(ax, 16, 70, 67, 77)
draw_line(ax, 16, 70, 34, 58)
draw_line(ax, 16, 70, 67, 58)

draw_line(ax, 16, 25, 67, 58)
draw_line(ax, 16, 25, 34, 38)
draw_line(ax, 16, 25, 67, 38)
draw_line(ax, 16, 25, 50, 18)

save_fig(fig, 'cu_boveda_despacho.png')

# ================= 6. CASOS DE USO: VITRINA SATÉLITE Y AUDITORÍA =================
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE CASOS DE USO — VITRINA SATÉLITE, TOKENS API Y AUDITORÍA", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

box = patches.FancyBboxPatch((28, 5), 68, 86, boxstyle="round,pad=1", facecolor='#F8FAFC', edgecolor=BLUE, linewidth=1.5, linestyle='--')
ax.add_patch(box)
ax.text(62, 88, "Subsistema de Interoperabilidad Externa y Auditoría", ha='center', fontsize=9, fontweight='bold', color=BLUE)

draw_actor(ax, 12, 70, "Super Administrador /\nAuditor")
draw_actor(ax, 12, 25, "Sistema Externo\n(Correos Market)")

draw_usecase(ax, 46, 77, 23, 9, "CU-24: Emitir Tokens de\nAPI Encriptados")
draw_usecase(ax, 78, 77, 23, 9, "CU-25: Exportar Contratos\nOpenAPI / Postman")
draw_usecase(ax, 46, 58, 23, 9, "CU-26: Curaduría de Vitrina\nPostal Satélite")
draw_usecase(ax, 78, 58, 23, 9, "CU-27: Consultar Bitácora\nde Auditoría de Acciones")
draw_usecase(ax, 46, 38, 23, 9, "CU-28: Registrar Revalorización\nde Plusvalía Filatélica")
draw_usecase(ax, 78, 38, 23, 9, "CU-29: Monitorear Telemetría\nWeb Zero-PII")
draw_usecase(ax, 62, 18, 23, 9, "CU-30: Consumir API Satélite\ncon Token de Acceso")

draw_line(ax, 16, 70, 34, 77)
draw_line(ax, 16, 70, 67, 77)
draw_line(ax, 16, 70, 34, 58)
draw_line(ax, 16, 70, 67, 58)
draw_line(ax, 16, 70, 34, 38)
draw_line(ax, 16, 70, 67, 38)

draw_line(ax, 16, 25, 50, 18)

save_fig(fig, 'cu_vitrina_auditoria.png')

# ================= 7. DIAGRAMA DE CLASES =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "DIAGRAMA DE CLASES DEL DOMINIO FILATÉLICO", ha='center', va='center', fontsize=11, fontweight='bold', color=NAVY)

def draw_class_box(ax, x, y, w, h, name, attrs, methods):
    # Header
    box = patches.Rectangle((x, y - h), w, h, facecolor='#F8FAFC', edgecolor=NAVY, linewidth=1.2)
    ax.add_patch(box)
    header = patches.Rectangle((x, y - 4), w, 4, facecolor='#E0F2FE', edgecolor=NAVY, linewidth=1.2)
    ax.add_patch(header)
    ax.text(x + w/2, y - 2, name, ha='center', va='center', fontsize=8, fontweight='bold', color=NAVY)
    # Attrs
    ax.text(x + 1, y - 5, "\n".join(attrs), va='top', fontsize=6.5, color='#1E293B')
    # Divider line
    ax.plot([x, x + w], [y - 4 - len(attrs)*1.6, y - 4 - len(attrs)*1.6], color=NAVY, lw=0.8)
    # Methods
    ax.text(x + 1, y - 5.5 - len(attrs)*1.6, "\n".join(methods), va='top', fontsize=6.5, color='#0284C7')

draw_class_box(ax, 5, 90, 26, 22, "Product", 
               ["- id: bigint", "- code: string", "- name: string", "- face_value: decimal", "- price: decimal", "- stock: int", "- condition: enum", "- vault_room: string", "- vault_cabinet: string"],
               ["+ adjustStock(qty: int)", "+ updateLocation(loc: Vault)", "+ revalue(newPrice: decimal)", "+ getHighResImageUrl(): string"])

draw_class_box(ax, 38, 90, 24, 18, "Category", 
               ["- id: bigint", "- name: string", "- slug: string", "- description: string", "- is_active: boolean"],
               ["+ getProducts(): Collection", "+ activate(): void", "+ deactivate(): void"])

draw_class_box(ax, 70, 90, 25, 18, "Emission", 
               ["- id: bigint", "- title: string", "- decree_number: string", "- launch_date: date", "- total_print_run: int"],
               ["+ getStamps(): Collection", "+ getPrintRunRemaining(): int"])

draw_class_box(ax, 5, 58, 26, 22, "Order", 
               ["- id: bigint", "- order_code: string", "- user_id: bigint", "- total_amount: decimal", "- status: OrderStatus", "- payment_method: string", "- tracking_code: string"],
               ["+ markPaid(): void", "+ sendToDispatchDesk(): void", "+ cancelOrder(): void", "+ generateInvoice(): Document"])

draw_class_box(ax, 38, 58, 24, 18, "OrderItem", 
               ["- id: bigint", "- order_id: bigint", "- product_id: bigint", "- quantity: int", "- unit_price: decimal"],
               ["+ getSubtotal(): decimal", "+ getProduct(): Product"])

draw_class_box(ax, 70, 58, 25, 20, "DispatchRecord", 
               ["- id: bigint", "- order_id: bigint", "- operator_id: bigint", "- glassine_verified: boolean", "- dispatch_status: string", "- dispatched_at: datetime"],
               ["+ confirmGlassinePackage(): void", "+ dispatchToPostalBag(): void"])

draw_class_box(ax, 5, 26, 26, 20, "User", 
               ["- id: bigint", "- name: string", "- email: string", "- password_hash: string", "- role: string", "- phone: string", "- is_collector: boolean"],
               ["+ assignRole(role: Role)", "+ hasPermission(p: string)", "+ createToken(): Token", "+ getOrderHistory(): Collection"])

draw_class_box(ax, 38, 26, 24, 18, "Revaluation", 
               ["- id: bigint", "- product_id: bigint", "- author_id: bigint", "- previous_price: decimal", "- new_price: decimal", "- rationale: string"],
               ["+ getDifference(): decimal", "+ auditLog(): void"])

draw_class_box(ax, 70, 26, 25, 18, "ApiToken", 
               ["- id: bigint", "- name: string", "- token_hash: string", "- encrypted_token: text", "- last_used_at: datetime", "- expires_at: datetime"],
               ["+ isValid(): boolean", "+ decryptToken(): string", "+ revoke(): void"])

# Connections
draw_line(ax, 31, 80, 38, 80, "1..*", False)
draw_line(ax, 62, 80, 70, 80, "1..*", False)
draw_line(ax, 18, 68, 18, 58, "1..*", False)
draw_line(ax, 31, 48, 38, 48, "1..*", False)
draw_line(ax, 62, 48, 70, 48, "1..1", False)
draw_line(ax, 18, 36, 18, 26, "1..*", False)
draw_line(ax, 50, 40, 50, 26, "1..*", False)
draw_line(ax, 82, 38, 82, 26, "1..*", False)

save_fig(fig, 'diagrama_clases.png')

# ================= 8. MODELO ENTIDAD-RELACIÓN =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "MODELO ENTIDAD-RELACIÓN (MER) RELACIONAL — SISTEMA FILATELIA", ha='center', va='center', fontsize=11, fontweight='bold', color=NAVY)

def draw_er_table(ax, x, y, w, h, table_name, pk, fks, cols):
    box = patches.Rectangle((x, y - h), w, h, facecolor='#FFFFFF', edgecolor=NAVY, linewidth=1.2)
    ax.add_patch(box)
    header = patches.Rectangle((x, y - 4), w, 4, facecolor='#0B3B60', edgecolor=NAVY, linewidth=1.2)
    ax.add_patch(header)
    ax.text(x + w/2, y - 2, table_name.upper(), ha='center', va='center', fontsize=7.5, fontweight='bold', color='white')
    
    text_lines = [f"[PK] {pk}"]
    for fk in fks:
        text_lines.append(f"[FK] {fk}")
    for col in cols:
        text_lines.append(f"     {col}")
    ax.text(x + 1, y - 5, "\n".join(text_lines), va='top', fontsize=6.2, color='#1E293B')

draw_er_table(ax, 5, 90, 26, 24, "products", "id: BIGINT", ["category_id: BIGINT", "emission_id: BIGINT"], 
              ["code: VARCHAR(50)", "name: VARCHAR(255)", "slug: VARCHAR(255)", "face_value: NUMERIC(10,2)", "price: NUMERIC(10,2)", "stock: INTEGER", "condition: VARCHAR(20)", "vault_room: VARCHAR(50)", "vault_cabinet: VARCHAR(50)", "image_url: TEXT"])

draw_er_table(ax, 38, 90, 24, 16, "categories", "id: BIGINT", [], 
              ["name: VARCHAR(100)", "slug: VARCHAR(100)", "description: TEXT", "is_active: BOOLEAN", "created_at: TIMESTAMP"])

draw_er_table(ax, 70, 90, 25, 18, "emissions", "id: BIGINT", [], 
              ["title: VARCHAR(255)", "slug: VARCHAR(255)", "decree_number: VARCHAR(100)", "launch_date: DATE", "print_run: INTEGER", "created_at: TIMESTAMP"])

draw_er_table(ax, 5, 56, 26, 22, "orders", "id: BIGINT", ["user_id: BIGINT"], 
              ["order_code: VARCHAR(50)", "customer_name: VARCHAR(150)", "customer_email: VARCHAR(150)", "total_amount: NUMERIC(10,2)", "status: VARCHAR(30)", "tracking_code: VARCHAR(60)", "payment_method: VARCHAR(50)", "created_at: TIMESTAMP"])

draw_er_table(ax, 38, 56, 24, 16, "order_items", "id: BIGINT", ["order_id: BIGINT", "product_id: BIGINT"], 
              ["quantity: INTEGER", "unit_price: NUMERIC(10,2)", "subtotal: NUMERIC(10,2)", "created_at: TIMESTAMP"])

draw_er_table(ax, 70, 56, 25, 18, "shipments", "id: BIGINT", ["order_id: BIGINT"], 
              ["tracking_code: VARCHAR(60)", "courier: VARCHAR(100)", "status: VARCHAR(30)", "shipped_at: TIMESTAMP", "delivered_at: TIMESTAMP"])

draw_er_table(ax, 5, 25, 26, 20, "users", "id: BIGINT", [], 
              ["name: VARCHAR(255)", "email: VARCHAR(255)", "password: VARCHAR(255)", "phone: VARCHAR(30)", "is_active: BOOLEAN", "created_at: TIMESTAMP"])

draw_er_table(ax, 38, 25, 24, 16, "revaluations", "id: BIGINT", ["product_id: BIGINT", "user_id: BIGINT"], 
              ["previous_price: NUMERIC(10,2)", "new_price: NUMERIC(10,2)", "rationale: TEXT", "created_at: TIMESTAMP"])

draw_er_table(ax, 70, 25, 25, 18, "audit_logs", "id: BIGINT", ["user_id: BIGINT"], 
              ["action: VARCHAR(100)", "module: VARCHAR(50)", "details: JSONB", "ip_address: VARCHAR(45)", "created_at: TIMESTAMP"])

draw_line(ax, 31, 80, 38, 80, "1:N", False)
draw_line(ax, 62, 80, 70, 80, "1:N", False)
draw_line(ax, 18, 66, 18, 56, "1:N", False)
draw_line(ax, 31, 46, 38, 46, "1:N", False)
draw_line(ax, 62, 46, 70, 46, "1:1", False)
draw_line(ax, 18, 34, 18, 25, "1:N", False)
draw_line(ax, 50, 40, 50, 25, "1:N", False)
draw_line(ax, 82, 38, 82, 25, "1:N", False)

save_fig(fig, 'modelo_entidad_relacion.png')

# ================= 9. ESTADOS: PEDIDOS Y SELLOS =================
fig, ax = plt.subplots(figsize=(10, 5.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE ESTADOS — CICLO DE VIDA DE PEDIDOS Y ESTADOS FILATÉLICOS", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

# Subgraph 1: Pedido
ax.text(25, 88, "Ciclo de Vida de una Orden de Compra", ha='center', fontsize=9, fontweight='bold', color=BLUE)

def draw_state(ax, x, y, text, color=BLUE):
    box = patches.FancyBboxPatch((x - 10, y - 4), 20, 8, boxstyle="round,pad=0.8", facecolor='#F0FDF4' if color=='#10B981' else '#EFF6FF', edgecolor=color, linewidth=1.5)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color=color)

# Initial circle
ax.add_patch(patches.Circle((25, 78), 2, facecolor=NAVY, edgecolor=NAVY))
ax.annotate('', xy=(25, 68), xytext=(25, 76), arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.5))

draw_state(ax, 25, 64, "PENDIENTE\n(Creado)")
ax.annotate('', xy=(25, 50), xytext=(25, 60), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))
ax.text(26, 55, "Pago Acreditado", fontsize=7, color='#64748B')

draw_state(ax, 25, 46, "PAGADO\n(En Bóveda)")
ax.annotate('', xy=(25, 32), xytext=(25, 42), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))
ax.text(26, 37, "Mesa Glassine OK", fontsize=7, color='#64748B')

draw_state(ax, 25, 28, "EN TRÁNSITO\n(Valija Postal)")
ax.annotate('', xy=(25, 14), xytext=(25, 24), arrowprops=dict(arrowstyle="->", color='#10B981', lw=1.5))
ax.text(26, 19, "Entrega Verificada", fontsize=7, color='#059669')

draw_state(ax, 25, 10, "ENTREGADO\n(Cerrado)", color='#10B981')

# Cancel branch
ax.annotate('', xy=(8, 28), xytext=(15, 64), arrowprops=dict(arrowstyle="->", color='#EF4444', lw=1.5))
draw_state(ax, 8, 24, "CANCELADO\n(Reembolso)", color='#EF4444')

# Subgraph 2: Sellos
ax.text(75, 88, "Estados Filatélicos y Calidad de Goma", ha='center', fontsize=9, fontweight='bold', color='#D97706')

draw_state(ax, 75, 76, "MINT NEVER HINGED\n(MINT_NH - Nueva sin charnela)", color='#059669')
ax.annotate('', xy=(75, 60), xytext=(75, 72), arrowprops=dict(arrowstyle="->", color='#64748B', lw=1.2))
ax.text(76, 66, "Manipulación con charnela", fontsize=7, color='#64748B')

draw_state(ax, 75, 56, "MINT HINGED\n(MINT_H - Goma original fijada)", color='#0284C7')
ax.annotate('', xy=(75, 40), xytext=(75, 52), arrowprops=dict(arrowstyle="->", color='#64748B', lw=1.2))
ax.text(76, 46, "Cancelación postal matasellos", fontsize=7, color='#64748B')

draw_state(ax, 75, 36, "USED / USADO\n(Sello circulado matasellado)", color='#D97706')
ax.annotate('', xy=(75, 20), xytext=(75, 32), arrowprops=dict(arrowstyle="->", color='#64748B', lw=1.2))
ax.text(76, 26, "Primer día de emisión oficial", fontsize=7, color='#64748B')

draw_state(ax, 75, 16, "FIRST DAY COVER\n(FDC - Sobre Primer Día)", color='#7C3AED')

save_fig(fig, 'estados_pedidos_sellos.png')

# ================= 10. ESTADOS: BÓVEDA Y DESPACHO =================
fig, ax = plt.subplots(figsize=(10, 5.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE ESTADOS — GESTIÓN DE CUSTODIA EN BÓVEDA Y MESA GLASSINE", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

ax.add_patch(patches.Circle((10, 50), 2.5, facecolor=NAVY, edgecolor=NAVY))
ax.annotate('', xy=(20, 50), xytext=(12.5, 50), arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.5))

draw_state(ax, 30, 50, "EN BÓVEDA\n(Ubicación Topográfica)", color=NAVY)
ax.annotate('', xy=(50, 50), xytext=(40, 50), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))
ax.text(45, 53, "Extracción\npor Pedido", ha='center', fontsize=7, color=BLUE)

draw_state(ax, 60, 50, "MESA DE DESPACHO\n(Peritaje & Empaque)", color='#D97706')
ax.annotate('', xy=(80, 50), xytext=(70, 50), arrowprops=dict(arrowstyle="->", color='#059669', lw=1.5))
ax.text(75, 53, "Ensobretado\nGlassine OK", ha='center', fontsize=7, color='#059669')

draw_state(ax, 90, 50, "EN VALIJA\n(Listo para Envío)", color='#059669')

# Return to vault condition
ax.annotate('', xy=(30, 42), xytext=(60, 42), arrowprops=dict(arrowstyle="->", color='#EF4444', lw=1.5, connectionstyle="arc3,rad=-0.3"))
ax.text(45, 34, "Cancelación de Orden -> Retorno y Reubicación en Bóveda", ha='center', fontsize=7.5, color='#EF4444', fontweight='bold')

save_fig(fig, 'estados_boveda_despacho.png')

# ================= 11. SECUENCIA: AUTENTICACIÓN =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "DIAGRAMA DE SECUENCIA — INICIO DE SESIÓN Y CONTROL SANCTUM (RBAC)", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

lifelines = [
    (15, "Coleccionista /\nAdmin"),
    (40, "Next.js Frontend\n(Client / SSR)"),
    (65, "Laravel 12 API\n(Sanctum Core)"),
    (90, "Base de Datos\nPostgreSQL")
]

for x, label in lifelines:
    ax.text(x, 90, label, ha='center', va='center', fontsize=8, fontweight='bold', color=NAVY, bbox=dict(boxstyle='square,pad=0.5', facecolor='#EFF6FF', edgecolor=NAVY))
    ax.plot([x, x], [84, 8], color='#94A3B8', linestyle='--', lw=1)

def draw_msg(ax, x1, x2, y, text, reply=False):
    style = '--' if reply else '-'
    ax.annotate('', xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=BLUE if not reply else '#059669', linestyle=style, lw=1.3))
    ax.text((x1 + x2)/2, y + 1.2, text, ha='center', va='bottom', fontsize=7, color='#1E293B')

draw_msg(ax, 15, 40, 78, "1: Ingresa email y contraseña en /login")
draw_msg(ax, 40, 65, 70, "2: POST /api/auth/login (credentials)")
draw_msg(ax, 65, 90, 62, "3: SELECT * FROM users WHERE email = ?")
draw_msg(ax, 90, 65, 54, "4: Retorna registro de usuario y password_hash", reply=True)
draw_msg(ax, 65, 65, 48, "5: Hash::check(password) & Spatie Roles")
draw_msg(ax, 65, 90, 42, "6: INSERT INTO personal_access_tokens (token)")
draw_msg(ax, 90, 65, 36, "7: Token ID generado y confirmado", reply=True)
draw_msg(ax, 65, 40, 28, "8: HTTP 200 { token, user, roles, permissions }", reply=True)
draw_msg(ax, 40, 40, 22, "9: Persiste sesión en cookie segura & Redirige")
draw_msg(ax, 40, 15, 14, "10: Muestra Dashboard o Catálogo autenticado", reply=True)

save_fig(fig, 'secuencia_autenticacion.png')

# ================= 12. SECUENCIA: COMPRA Y PERITAJE =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "DIAGRAMA DE SECUENCIA — PERITAJE VISUAL 10X Y PROCESO DE COMPRA", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

lifelines = [
    (15, "Coleccionista"),
    (40, "Visor Lupa 10x\n(Canvas Client)"),
    (65, "Laravel Backend\n(Orders Controller)"),
    (90, "Base de Datos\n(Transacción ACID)")
]

for x, label in lifelines:
    ax.text(x, 90, label, ha='center', va='center', fontsize=8, fontweight='bold', color=NAVY, bbox=dict(boxstyle='square,pad=0.5', facecolor='#EFF6FF', edgecolor=NAVY))
    ax.plot([x, x], [84, 8], color='#94A3B8', linestyle='--', lw=1)

draw_msg(ax, 15, 40, 78, "1: Abre /catalogo/[slug] y activa zoom peritaje")
draw_msg(ax, 40, 40, 70, "2: Renderiza canvas con coordenadas X/Y a 10x")
draw_msg(ax, 15, 40, 62, "3: Clic en 'Añadir al Carrito' y Checkout")
draw_msg(ax, 40, 65, 54, "4: POST /api/orders (items, shipping_info)")
draw_msg(ax, 65, 90, 46, "5: DB::beginTransaction() & SELECT stock FOR UPDATE")
draw_msg(ax, 90, 65, 38, "6: Verifica stock disponible en Bóveda", reply=True)
draw_msg(ax, 65, 90, 30, "7: INSERT INTO orders, order_items & UPDATE stock")
draw_msg(ax, 90, 65, 22, "8: DB::commit() & Genera tracking_code", reply=True)
draw_msg(ax, 65, 40, 15, "9: HTTP 201 { order_code, tracking_code, status }", reply=True)
draw_msg(ax, 40, 15, 9, "10: Notifica orden confirmada y muestra voucher", reply=True)

save_fig(fig, 'secuencia_compra_peritaje.png')

# ================= 13. SECUENCIA: MESA DESPACHO GLASSINE =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "DIAGRAMA DE SECUENCIA — DESPACHO Y EMPAQUE PROTECTOR EN PAPEL GLASSINE", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

lifelines = [
    (15, "Operador de\nDespacho"),
    (40, "Mesa Despacho\n(Panel Admin)"),
    (65, "Laravel API\n(AdminController)"),
    (90, "Base de Datos\n(Audit & Stock)")
]

for x, label in lifelines:
    ax.text(x, 90, label, ha='center', va='center', fontsize=8, fontweight='bold', color=NAVY, bbox=dict(boxstyle='square,pad=0.5', facecolor='#EFF6FF', edgecolor=NAVY))
    ax.plot([x, x], [84, 8], color='#94A3B8', linestyle='--', lw=1)

draw_msg(ax, 15, 40, 78, "1: Consulta cola de órdenes pagadas (/admin/mesa-despacho)")
draw_msg(ax, 40, 65, 70, "2: GET /api/admin/dispatch-queue")
draw_msg(ax, 65, 90, 62, "3: SELECT * FROM orders WHERE status = 'pagado'")
draw_msg(ax, 90, 65, 54, "4: Retorna lista con topografía de bóveda asignada", reply=True)
draw_msg(ax, 15, 40, 46, "5: Extrae pieza física y marca 'Empaque Glassine OK'")
draw_msg(ax, 40, 65, 38, "6: POST /api/admin/dispatch-queue/{id}/glassine")
draw_msg(ax, 65, 90, 30, "7: UPDATE orders SET glassine_verified = true")
draw_msg(ax, 15, 40, 22, "8: Clic en 'Confirmar Despacho a Valija'")
draw_msg(ax, 40, 65, 15, "9: POST /api/admin/dispatch-queue/confirm")
draw_msg(ax, 65, 90, 9, "10: INSERT INTO shipments & UPDATE order status 'en_transito'")

save_fig(fig, 'secuencia_despacho_glassine.png')

# ================= 14. SECUENCIA: API SATÉLITE =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "DIAGRAMA DE SECUENCIA — CONSUMO POR VITRINA SATÉLITE (API TOKEN)", ha='center', va='center', fontsize=10.5, fontweight='bold', color=NAVY)

lifelines = [
    (15, "Correos Market\n(Sistema Satélite)"),
    (40, "Proxy Inverso Nginx\n(SSL/TLS 443)"),
    (65, "Laravel Gateway\n(Token Middleware)"),
    (90, "Base de Datos\n(Tokens & Catálogo)")
]

for x, label in lifelines:
    ax.text(x, 90, label, ha='center', va='center', fontsize=8, fontweight='bold', color=NAVY, bbox=dict(boxstyle='square,pad=0.5', facecolor='#EFF6FF', edgecolor=NAVY))
    ax.plot([x, x], [84, 8], color='#94A3B8', linestyle='--', lw=1)

draw_msg(ax, 15, 40, 78, "1: GET /api/external/showcase (Bearer sat_live_token)")
draw_msg(ax, 40, 65, 70, "2: Petición HTTPS validada hacia PHP-FPM")
draw_msg(ax, 65, 90, 62, "3: SELECT * FROM personal_access_tokens WHERE hash = ?")
draw_msg(ax, 90, 65, 54, "4: Token válido con permiso 'satelite:read'", reply=True)
draw_msg(ax, 65, 90, 46, "5: SELECT * FROM products WHERE in_showcase = true")
draw_msg(ax, 90, 65, 38, "6: Retorna piezas destacadas con imágenes absolutas", reply=True)
draw_msg(ax, 65, 65, 30, "7: Formatea URLs absolutas y metadatos de vitrina")
draw_msg(ax, 65, 40, 22, "8: HTTP 200 { success: true, count: 12, data: [...] }", reply=True)
draw_msg(ax, 40, 15, 14, "9: Renderiza catálogo postal en portal externo", reply=True)

save_fig(fig, 'secuencia_api_satelite.png')

# ================= 15. DESPLIEGUE =================
fig, ax = plt.subplots(figsize=(10, 6), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 96, "DIAGRAMA DE DESPLIEGUE — INFRAESTRUCTURA DE PRODUCCIÓN (AGBC)", ha='center', va='center', fontsize=11, fontweight='bold', color=NAVY)

# Node 1: Clientes
n1 = patches.FancyBboxPatch((5, 30), 22, 40, boxstyle="round,pad=1", facecolor='#F8FAFC', edgecolor=NAVY, linewidth=1.5)
ax.add_patch(n1)
ax.text(16, 66, "Clientes &\nNavegadores", ha='center', fontsize=9, fontweight='bold', color=NAVY)
ax.text(16, 50, "- Coleccionistas Web\n- Móviles Android/iOS\n- Operadores AGBC\n- Correos Market (API)", ha='center', fontsize=7.5, color='#334155')

# Node 2: Servidor Web Nginx
n2 = patches.FancyBboxPatch((35, 20), 28, 60, boxstyle="round,pad=1", facecolor='#EFF6FF', edgecolor=BLUE, linewidth=1.5)
ax.add_patch(n2)
ax.text(49, 75, "Servidor Web Nginx\n(Reverse Proxy & SSL)", ha='center', fontsize=9, fontweight='bold', color=BLUE)
ax.text(49, 62, "Puerto 443 HTTPS / TLS v1.3\nCertificados Let's Encrypt / AGBC\nTerminación SSL & Cabeceras Seguras\n(HSTS, CSP, X-Frame-Options)", ha='center', fontsize=7.2, color='#1E293B')
ax.text(49, 42, "Rutas Frontend -> localhost:3000\nRutas API (/api) -> php-fpm:9000\nArchivos (/storage) -> Disco Local", ha='center', fontsize=7.2, color='#0284C7')

# Node 3: Servidor de Aplicación
n3 = patches.FancyBboxPatch((70, 48), 26, 32, boxstyle="round,pad=1", facecolor='#FEF3C7', edgecolor=GOLD, linewidth=1.5)
ax.add_patch(n3)
ax.text(83, 75, "Servidor de Aplicación\nNext.js 16 (Node.js)", ha='center', fontsize=8.5, fontweight='bold', color='#92400E')
ax.text(83, 62, "Daemon PM2 / Systemd\nPuerto 3000\nSSR & React Server Actions\nTailwind CSS Compiler", ha='center', fontsize=7.2, color='#78350F')

# Node 4: Backend & DB
n4 = patches.FancyBboxPatch((70, 8), 26, 34, boxstyle="round,pad=1", facecolor='#F1F5F9', edgecolor='#475569', linewidth=1.5)
ax.add_patch(n4)
ax.text(83, 37, "Backend & Base de Datos\nLaravel 12 / PostgreSQL", ha='center', fontsize=8.5, fontweight='bold', color='#334155')
ax.text(83, 22, "PHP 8.2-FPM & Artisan\nPostgreSQL 16 Relacional\nAlmacenamiento Local de Imágenes\nWorker de Tareas & Logs", ha='center', fontsize=7.2, color='#1E293B')

# Connect arrows
ax.annotate('', xy=(35, 50), xytext=(27, 50), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.8))
ax.text(31, 52, "HTTPS", ha='center', fontsize=7.5, fontweight='bold', color=NAVY)

ax.annotate('', xy=(70, 64), xytext=(63, 64), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.8))
ax.text(66.5, 66, "Proxy", ha='center', fontsize=7.5, fontweight='bold', color=BLUE)

ax.annotate('', xy=(70, 25), xytext=(63, 25), arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.8))
ax.text(66.5, 27, "FastCGI", ha='center', fontsize=7.5, fontweight='bold', color=GOLD)

save_fig(fig, 'diagrama_despliegue.png')

# ================= 16. MAPA NAVEGACIONAL =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "MAPA NAVEGACIONAL DEL SISTEMA FILATELIA BOLIVIA", ha='center', va='center', fontsize=11, fontweight='bold', color=NAVY)

# Root
r = patches.FancyBboxPatch((40, 86), 20, 8, boxstyle="round,pad=0.5", facecolor=NAVY, edgecolor=NAVY)
ax.add_patch(r)
ax.text(50, 90, "PORTADA PRINCIPAL\n(/)", ha='center', va='center', fontsize=8, fontweight='bold', color='white')

# Level 1 Public
pub_routes = [
    (10, 72, "Catálogo\n(/catalogo)"),
    (26, 72, "Ficha y Lupa\n(/catalogo/[slug])"),
    (42, 72, "Historia Postal\n(/historia)"),
    (58, 72, "Certificación\n(/certificacion)"),
    (74, 72, "Seguimiento\n(/seguimiento)"),
    (90, 72, "Registro / Login\n(/login, /registro)")
]

for x, y, label in pub_routes:
    b = patches.FancyBboxPatch((x - 7, y - 4), 14, 8, boxstyle="round,pad=0.5", facecolor='#E0F2FE', edgecolor=BLUE)
    ax.add_patch(b)
    ax.text(x, y, label, ha='center', va='center', fontsize=7, color=NAVY)
    ax.plot([50, x], [86, y + 4], color='#94A3B8', lw=1)

# Level 1 Admin Branch
ax.plot([50, 50], [86, 56], color=GOLD, lw=2)
adm_root = patches.FancyBboxPatch((38, 48), 24, 8, boxstyle="round,pad=0.5", facecolor='#FEF3C7', edgecolor=GOLD, linewidth=1.5)
ax.add_patch(adm_root)
ax.text(50, 52, "PANEL ADMINISTRATIVO\n(/admin - RBAC)", ha='center', va='center', fontsize=8, fontweight='bold', color='#92400E')

# Level 2 Admin Modules
admin_modules = [
    (8, 34, "Dashboard\n(/admin)"),
    (22, 34, "Pedidos\n(/pedidos)"),
    (36, 34, "Piezas Postales\n(/piezas)"),
    (50, 34, "Disponibilidad\n(/disponibilidad)"),
    (64, 34, "Categorías\n(/categorias)"),
    (78, 34, "Emisiones\n(/emisiones)"),
    (92, 34, "Bóveda Topog.\n(/inventario)")
]

for x, y, label in admin_modules:
    b = patches.FancyBboxPatch((x - 6, y - 4), 12, 8, boxstyle="round,pad=0.5", facecolor='#F8FAFC', edgecolor='#475569')
    ax.add_patch(b)
    ax.text(x, y, label, ha='center', va='center', fontsize=6.5, color='#1E293B')
    ax.plot([50, x], [48, y + 4], color='#CBD5E1', lw=0.8)

admin_modules2 = [
    (8, 14, "Mesa Glassine\n(/mesa-despacho)"),
    (22, 14, "Valijas Envíos\n(/despacho)"),
    (36, 14, "Logs Sistema\n(/logs)"),
    (50, 14, "Métricas Zero-PII\n(/metricas)"),
    (64, 14, "Vitrina Satélite\n(/vitrina)"),
    (78, 14, "API Tokens\n(/api-keys)"),
    (92, 14, "Roles y RBAC\n(/roles-permisos)")
]

for x, y, label in admin_modules2:
    b = patches.FancyBboxPatch((x - 6, y - 4), 12, 8, boxstyle="round,pad=0.5", facecolor='#F8FAFC', edgecolor='#475569')
    ax.add_patch(b)
    ax.text(x, y, label, ha='center', va='center', fontsize=6.5, color='#1E293B')
    ax.plot([50, x], [48, y + 4], color='#CBD5E1', lw=0.8)

save_fig(fig, 'mapa_navegacional.png')

# ================= 17. FLUJOGRAMA PROCESO PRINCIPAL =================
fig, ax = plt.subplots(figsize=(10, 6.5), facecolor=BG_COLOR)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
ax.text(50, 97, "FLUJOGRAMA DEL PROCESO FILATÉLICO PRINCIPAL", ha='center', va='center', fontsize=11, fontweight='bold', color=NAVY)

def draw_flow_box(ax, x, y, w, h, text, color=BLUE):
    box = patches.FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.5", facecolor='#EFF6FF' if color==BLUE else '#FEF3C7', edgecolor=color, linewidth=1.5)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color=color)

def draw_decision(ax, x, y, text):
    d = patches.Polygon([[x, y + 5], [x + 9, y], [x, y - 5], [x - 9, y]], facecolor='#FFFBEB', edgecolor=GOLD, linewidth=1.5)
    ax.add_patch(d)
    ax.text(x, y, text, ha='center', va='center', fontsize=7, fontweight='bold', color='#92400E')

# Start
ax.add_patch(patches.Circle((50, 90), 2.5, facecolor=NAVY, edgecolor=NAVY))
ax.annotate('', xy=(50, 82), xytext=(50, 87.5), arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.5))

draw_flow_box(ax, 50, 78, 38, 7, "1. Exploración en Catálogo & Peritaje Lupa 10x")
ax.annotate('', xy=(50, 70), xytext=(50, 74.5), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))

draw_flow_box(ax, 50, 66, 38, 7, "2. Añadir Piezas al Carrito y Proceder a Checkout")
ax.annotate('', xy=(50, 58), xytext=(50, 62.5), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))

draw_decision(ax, 50, 52, "¿Stock en\nBóveda?")
ax.annotate('', xy=(50, 42), xytext=(50, 47), arrowprops=dict(arrowstyle="->", color='#059669', lw=1.5))
ax.text(52, 44, "Sí (Disponible)", fontsize=7, color='#059669', fontweight='bold')

# No stock branch
ax.annotate('', xy=(20, 52), xytext=(41, 52), arrowprops=dict(arrowstyle="->", color='#EF4444', lw=1.5))
draw_flow_box(ax, 14, 52, 12, 6, "Agotado", color='#EF4444')
ax.text(30, 54, "No", fontsize=7, color='#EF4444', fontweight='bold')

draw_flow_box(ax, 50, 38, 42, 7, "3. Confirmación de Pago & Reserva Transaccional ACID")
ax.annotate('', xy=(50, 30), xytext=(50, 34.5), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))

draw_flow_box(ax, 50, 26, 42, 7, "4. Mesa de Despacho: Extracción y Empaque Glassine")
ax.annotate('', xy=(50, 18), xytext=(50, 22.5), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))

draw_flow_box(ax, 50, 14, 42, 7, "5. Generación de Valija Postal & Código de Seguimiento", color='#059669')
ax.annotate('', xy=(50, 6), xytext=(50, 10.5), arrowprops=dict(arrowstyle="->", color='#059669', lw=1.5))

# End
ax.add_patch(patches.Circle((50, 3.5), 2.5, facecolor='#059669', edgecolor=NAVY))
ax.text(50, -1, "FIN DEL PROCESO", ha='center', fontsize=7.5, fontweight='bold', color=NAVY)

save_fig(fig, 'flujograma_proceso_principal.png')

print("All 17 diagrams successfully generated!")
