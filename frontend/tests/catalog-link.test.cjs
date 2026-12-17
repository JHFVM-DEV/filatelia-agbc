const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const Module = require('node:module');
const ts = require('typescript');
function load(relative, overrides = {}) {
  const filename = path.resolve(__dirname, relative);
  const mod = new Module(filename);
  const originalRequire = mod.require.bind(mod);
  mod.require = name => Object.hasOwn(overrides, name) ? overrides[name] : originalRequire(name);
  mod._compile(ts.transpileModule(fs.readFileSync(filename, 'utf8'), { compilerOptions: { module: ts.ModuleKind.CommonJS, jsx: ts.JsxEmit.ReactJSX } }).outputText, filename);
  return mod.exports;
}
const api = load('../src/config/api.ts');
const { catalogPieceUrl, mapCatalogProduct } = load('../src/lib/catalog-product.ts', { '@/config/api': api });
const slug = 'campana-filatelica-feliz-sello-postal-2001';
const { PurchaseBanner, canPurchase } = load('../src/components/PurchaseBanner.tsx', { 'react/jsx-runtime': require('react/jsx-runtime') });

test('disabled and sold-out pieces retain distinct banners and cannot be purchased', () => {
  assert.equal(canPurchase({ stock: 5, is_active: true }), true);
  assert.equal(canPurchase({ stock: 5, is_active: false }), false);
  assert.equal(canPurchase({ stock: 0, is_active: true }), false);
  assert.equal(PurchaseBanner({ stamp: { stock: 5, is_active: true } }), null);
  assert.equal(PurchaseBanner({ stamp: { stock: 5, is_active: false } }), null);
  assert.equal(PurchaseBanner({ stamp: { stock: 0, is_active: false } }).props.children, 'AGOTADO');
  assert.equal(mapCatalogProduct({ id: 1, name: 'Inactivo', slug, price: '3.00', year: 2026, stock: 5, is_active: false }).is_active, false);
});

test('the company showcase buy link keeps both the piece and purchase action', () => {
  const url = new URL(catalogPieceUrl(slug, 'buy'), 'https://filatelia.correos.gob.bo');
  assert.equal(url.pathname, '/catalogo');
  assert.equal(url.searchParams.get('pieza'), slug);
  assert.equal(url.searchParams.get('action'), 'buy');
});

test('technical sheet links and unsupported actions do not trigger a purchase', () => {
  for (const action of [undefined, 'delete', ['buy', 'delete']]) {
    const url = new URL(catalogPieceUrl(slug, action), 'https://filatelia.correos.gob.bo');
    assert.equal(url.searchParams.get('pieza'), slug);
    assert.equal(url.searchParams.has('action'), false);
  }
});

test('special characters in a slug cannot inject a purchase action', () => {
  const url = new URL(catalogPieceUrl('pieza&action=buy'), 'https://filatelia.correos.gob.bo');
  assert.equal(url.searchParams.get('pieza'), 'pieza&action=buy');
  assert.equal(url.searchParams.has('action'), false);
});

test('the linked product uses actual database ids, prices and availability instead of seed values', () => {
  const stamp = mapCatalogProduct({ id: 713, name: 'Estoy feliz', slug, year: 2001, price: '2.50', stock: 0,
    face_value: 'Bs 2.50', front_image: '/storage/product-images/actual.png' });
  assert.equal(stamp.id, 713);
  assert.equal(stamp.price, 2.5);
  assert.equal(stamp.stock, 0);
  assert.equal(stamp.front_image, '/storage/product-images/actual.png');
  assert.equal(stamp.perforation, '');
  assert.equal(stamp.printing_technique, '');
});

 test('compound face values match the denominations printed on all nine pieces', () => {
  const groups = [
    [['50-anos-abolicion-pongueaje-mita-1995', '50-anos-abolicion-pongueaje-mitaje-1995-190'], 'Bs 4.80'],
    [['bodas-de-oro-cefilco-cochabamba-2007', 'cefilco-homenaje-cfc-cochabamba-2007'], 'Bs 9.50'],
    [['camara-nacional-industrias-75-anos-2007', 'camara-nacional-industrias-75-anos-2007-9bs'], 'Bs 21.00'],
    [['navidad-arte-sacro-triptico-2007', 'navidad-arte-sacro-epifania-2007', 'navidad-arte-sacro-sagrada-familia-2007'], 'Bs 14.00'],
  ];
  for (const [slugs, total] of groups) for (const slug of slugs) {
    const piece = mapCatalogProduct({ id: 1, name: slug, slug, price: 4, year: 2007, face_value: 'Bs 1.00' });
    assert.ok(piece.face_value.startsWith(total), slug);
    assert.equal(piece.price, 4);
  }
  assert.equal(mapCatalogProduct({ id: 1, name: 'Otra Navidad', slug: 'navidad-otra-2007', price: 7, year: 2007, face_value: 'Bs 7.00' }).face_value, 'Bs 7.00');
 });
