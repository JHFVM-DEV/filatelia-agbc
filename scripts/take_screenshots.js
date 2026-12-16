const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');
const http = require('http');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const OUTPUT_DIR = path.join(__dirname, '..', 'docs', 'screenshots');

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

async function loginApi() {
  return new Promise((resolve, reject) => {
    const postData = JSON.stringify({
      email: 'admin@filatelia.bo',
      password: 'Admin12345!'
    });

    const req = http.request({
      hostname: '127.0.0.1',
      port: 8000,
      path: '/api/auth/login',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Content-Length': Buffer.byteLength(postData)
      }
    }, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          const parsed = JSON.parse(data);
          resolve(parsed);
        } catch (e) {
          reject(e);
        }
      });
    });

    req.on('error', reject);
    req.write(postData);
    req.end();
  });
}

async function main() {
  console.log('Obteniendo credenciales de API...');
  const authResponse = await loginApi();
  console.log('Token obtenido:', authResponse.token ? 'OK' : 'FALLO');

  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--window-size=1366,768']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1366, height: 768 });

  // 1. Páginas Públicas
  const publicPages = [
    { name: '01_portada.png', url: 'http://localhost:3000' },
    { name: '02_catalogo.png', url: 'http://localhost:3000/catalogo' },
    { name: '03_ficha_tecnica.png', url: 'http://localhost:3000/catalogo/sello-150-anos-primer-sello-postal-boliviano-2017' },
    { name: '04_historia.png', url: 'http://localhost:3000/historia' },
    { name: '05_certificacion.png', url: 'http://localhost:3000/certificacion' },
    { name: '06_registro.png', url: 'http://localhost:3000/registro' },
  ];

  for (const item of publicPages) {
    try {
      console.log(`Capturando pública: ${item.name} (${item.url})`);
      await page.goto(item.url, { waitUntil: 'networkidle2', timeout: 30000 });
      await new Promise(r => setTimeout(r, 1000));
      await page.screenshot({ path: path.join(OUTPUT_DIR, item.name) });
    } catch (e) {
      console.error(`Error en ${item.name}:`, e.message);
    }
  }

  // Inyectar autenticación en localStorage
  console.log('Inyectando sesión de Super Administrador...');
  await page.goto('http://localhost:3000', { waitUntil: 'networkidle2' });
  await page.evaluate((token, user) => {
    localStorage.setItem('filatelia_token', token);
    localStorage.setItem('filatelia_user', JSON.stringify({
      ...user,
      permissions: ['*']
    }));
  }, authResponse.token, authResponse.user);

  // 2. Páginas Administrativas
  const adminPages = [
    { name: '07_admin_dashboard.png', url: 'http://localhost:3000/admin' },
    { name: '08_admin_pedidos.png', url: 'http://localhost:3000/admin/pedidos' },
    { name: '09_admin_piezas.png', url: 'http://localhost:3000/admin/piezas' },
    { name: '10_admin_disponibilidad.png', url: 'http://localhost:3000/admin/disponibilidad' },
    { name: '11_admin_categorias.png', url: 'http://localhost:3000/admin/categorias' },
    { name: '12_admin_emisiones.png', url: 'http://localhost:3000/admin/emisiones' },
    { name: '13_admin_inventario.png', url: 'http://localhost:3000/admin/inventario' },
    { name: '14_admin_mesa_despacho.png', url: 'http://localhost:3000/admin/mesa-despacho' },
    { name: '15_admin_despacho.png', url: 'http://localhost:3000/admin/despacho' },
    { name: '16_admin_logs.png', url: 'http://localhost:3000/admin/logs' },
    { name: '17_admin_metricas.png', url: 'http://localhost:3000/admin/metricas' },
    { name: '18_admin_vitrina.png', url: 'http://localhost:3000/admin/vitrina-portal' },
    { name: '19_admin_api_keys.png', url: 'http://localhost:3000/admin/api-keys' },
    { name: '20_admin_users.png', url: 'http://localhost:3000/admin/users' },
    { name: '21_admin_roles_permisos.png', url: 'http://localhost:3000/admin/roles-permisos' },
    { name: '22_admin_pulse.png', url: 'http://localhost:3000/admin/pulse' },
    { name: '23_admin_fichas_almacen.png', url: 'http://localhost:3000/admin/fichas-almacen' },
  ];

  for (const item of adminPages) {
    try {
      console.log(`Capturando admin: ${item.name} (${item.url})`);
      await page.goto(item.url, { waitUntil: 'networkidle2', timeout: 30000 });
      await new Promise(r => setTimeout(r, 1200));
      await page.screenshot({ path: path.join(OUTPUT_DIR, item.name) });
    } catch (e) {
      console.error(`Error en ${item.name}:`, e.message);
    }
  }

  await browser.close();
  console.log('Capturas completadas con éxito en:', OUTPUT_DIR);
}

main().catch(err => {
  console.error('Error general en script de capturas:', err);
  process.exit(1);
});
