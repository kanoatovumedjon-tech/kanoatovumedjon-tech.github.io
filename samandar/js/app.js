import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { PROJECT, TOWERS, FLOOR_H, BLD, TEMPLATES, STATUS, getFloor, toFloor, aptRect, fmt, typeName } from './data.js';

const $ = s => document.querySelector(s);
const SVGNS = 'http://www.w3.org/2000/svg';
const svgEl = (tag, attrs = {}, parent) => {
  const e = document.createElementNS(SVGNS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e);
  return e;
};

/* ---------------- 3D СЦЕНА ---------------- */
const canvas = $('#scene');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 1.75));
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;

const scene = new THREE.Scene();
{
  const c = document.createElement('canvas'); c.width = 2; c.height = 256;
  const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#0b1422'); gr.addColorStop(0.5, '#1f3350'); gr.addColorStop(0.8, '#6a7f98'); gr.addColorStop(1, '#c9b48e');
  g.fillStyle = gr; g.fillRect(0, 0, 2, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  scene.background = t;
}
scene.fog = new THREE.Fog(0x2a3d58, 160, 420);

const camera = new THREE.PerspectiveCamera(38, 1, 1, 1000);
camera.position.set(95, 70, 120);

const controls = new OrbitControls(camera, canvas);
controls.target.set(0, 26, -3);
controls.enableDamping = true;
controls.dampingFactor = 0.08;
controls.minDistance = 45;
controls.maxDistance = 260;
controls.maxPolarAngle = Math.PI * 0.48;
controls.enablePan = false;
controls.autoRotate = true;
controls.autoRotateSpeed = 0.35;

scene.add(new THREE.HemisphereLight(0xdfe9ff, 0x3a3228, 1.25));
const sun = new THREE.DirectionalLight(0xffe3b8, 2.2);
sun.position.set(-60, 120, 80);
scene.add(sun);

// Земля, дороги, деревья
const ground = new THREE.Mesh(new THREE.CircleGeometry(260, 48), new THREE.MeshLambertMaterial({ color: 0x2b3a2f }));
ground.rotation.x = -Math.PI / 2;
scene.add(ground);
const plaza = new THREE.Mesh(new THREE.PlaneGeometry(90, 60), new THREE.MeshLambertMaterial({ color: 0xcfc4ae }));
plaza.rotation.x = -Math.PI / 2; plaza.position.set(0, 0.05, -3);
scene.add(plaza);
const roadMat = new THREE.MeshLambertMaterial({ color: 0x3b3f46 });
for (const [w, d, x, z] of [[260, 10, 0, 38], [10, 260, -55, 0]]) {
  const r = new THREE.Mesh(new THREE.PlaneGeometry(w, d), roadMat);
  r.rotation.x = -Math.PI / 2; r.position.set(x, 0.08, z); scene.add(r);
}
{
  const n = 70, trunk = new THREE.CylinderGeometry(0.25, 0.35, 2, 5).translate(0, 1, 0);
  const crown = new THREE.IcosahedronGeometry(2.2, 0).translate(0, 3.6, 0);
  const tm = new THREE.InstancedMesh(trunk, new THREE.MeshLambertMaterial({ color: 0x5a4632 }), n);
  const cm = new THREE.InstancedMesh(crown, new THREE.MeshLambertMaterial({ color: 0x4f7a4a, flatShading: true }), n);
  const m = new THREE.Matrix4(); let i = 0, s = 7;
  const rnd = () => ((s = (s * 9301 + 49297) % 233280) / 233280);
  while (i < n) {
    const x = (rnd() - 0.5) * 150, z = (rnd() - 0.5) * 120;
    if (Math.abs(x) < 46 && Math.abs(z + 3) < 31) { if (rnd() > 0.25) continue; if (Math.abs(x) < 30 && Math.abs(z + 3) < 16) continue; }
    if (Math.abs(z - 38) < 7 || Math.abs(x + 55) < 7) continue;
    const k = 0.7 + rnd() * 0.7;
    m.makeScale(k, k, k).setPosition(x, 0, z);
    tm.setMatrixAt(i, m); cm.setMatrixAt(i, m); i++;
  }
  scene.add(tm, cm);
}

// Текстура фасада (один этаж) рисуется на canvas — без загрузки картинок
function facadeTexture() {
  const c = document.createElement('canvas'); c.width = 512; c.height = 64;
  const g = c.getContext('2d');
  g.fillStyle = '#e8dfcd'; g.fillRect(0, 0, 512, 64);
  const n = 8, pw = 512 / n;
  for (let i = 0; i < n; i++) {
    const x = i * pw + 6, w = pw - 12;
    const gr = g.createLinearGradient(0, 8, 0, 58);
    gr.addColorStop(0, '#7fa3c4'); gr.addColorStop(1, '#25405e');
    g.fillStyle = gr; g.fillRect(x, 8, w, 50);
    g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(x, 8, w * 0.35, 50);
    g.fillStyle = '#c8a46a'; g.fillRect(x + w / 2 - 1, 8, 2, 50);
  }
  g.fillStyle = '#b89a6a'; g.fillRect(0, 60, 512, 4);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  return t;
}
const facade = facadeTexture();
const floorGeo = new THREE.BoxGeometry(BLD.w, FLOOR_H, BLD.d);
const slabGeo = new THREE.BoxGeometry(BLD.w + 0.6, 0.25, BLD.d + 0.6);
const slabMat = new THREE.MeshLambertMaterial({ color: 0xf2ebdd });
const topMat = new THREE.MeshLambertMaterial({ color: 0xd8cdb8 });
const HL = new THREE.Color(0xc8a46a), HL_SEL = new THREE.Color(0xe2c48f), BLACK = new THREE.Color(0);

const floorMeshes = [];
const towerGroups = {};
function buildTower(t) {
  const g = new THREE.Group();
  g.position.set(t.x, 0, t.z);
  const podium = new THREE.Mesh(new THREE.BoxGeometry(BLD.w + 4, 5, BLD.d + 4), new THREE.MeshLambertMaterial({ color: 0x2d3c52 }));
  podium.position.y = 2.5; g.add(podium);
  for (let f = 1; f <= t.floors; f++) {
    const mat = new THREE.MeshStandardMaterial({ map: facade, roughness: 0.55, metalness: 0.1, emissive: 0x000000 });
    const mesh = new THREE.Mesh(floorGeo, [mat, mat, topMat, topMat, mat, mat]);
    mesh.position.y = 5 + (f - 0.5) * FLOOR_H;
    mesh.userData = { tower: t.id, floor: f, mat };
    g.add(mesh); floorMeshes.push(mesh);
    const slab = new THREE.Mesh(slabGeo, slabMat);
    slab.position.y = 5 + f * FLOOR_H; g.add(slab);
  }
  const crown = new THREE.Mesh(new THREE.BoxGeometry(BLD.w * 0.6, 4, BLD.d * 0.6), new THREE.MeshStandardMaterial({ color: 0xc8a46a, metalness: 0.6, roughness: 0.35 }));
  crown.position.y = 5 + t.floors * FLOOR_H + 2; g.add(crown);
  scene.add(g); towerGroups[t.id] = g;
}
TOWERS.forEach(buildTower);

// Своя модель: samandar/assets/model.glb (включается в data.js → PROJECT.model.enabled)
async function loadCustomModel() {
  const { GLTFLoader } = await import('three/addons/loaders/GLTFLoader.js');
  const gltf = await new GLTFLoader().loadAsync(PROJECT.model.url);
  const t = TOWERS[0], g = towerGroups[t.id];
  const model = gltf.scene;
  const box = new THREE.Box3().setFromObject(model);
  const size = box.getSize(new THREE.Vector3());
  const targetH = 5 + t.floors * FLOOR_H;
  const k = targetH / size.y;
  model.scale.setScalar(k);
  box.setFromObject(model);
  const c = box.getCenter(new THREE.Vector3());
  model.position.set(t.x - c.x, -box.min.y, t.z - c.z);
  scene.add(model);
  // Скрываем процедурную башню, этажи превращаем в прозрачные зоны для ховера
  g.children.forEach(ch => { if (!ch.userData.floor) ch.visible = false; });
  const sz = box.getSize(new THREE.Vector3());
  floorMeshes.filter(m => m.userData.tower === t.id).forEach(m => {
    const mat = new THREE.MeshBasicMaterial({ color: 0xc8a46a, transparent: true, opacity: 0, depthWrite: false });
    m.material = mat; m.userData.mat = mat; m.userData.overlay = true;
    m.scale.set((sz.x + 0.4) / BLD.w, 1, (sz.z + 0.4) / BLD.d);
  });
  dirty = true;
}
if (PROJECT.model.enabled) loadCustomModel().catch(e => console.warn('Модель не загружена:', e));

/* ---- ховер этажей ---- */
const ray = new THREE.Raycaster();
const ptr = new THREE.Vector2();
const tip = $('#tip');
let hovered = null, selected = null, dirty = true, ptrEvent = null;

function paint(mesh, on, sel) {
  const { mat, overlay } = mesh.userData;
  if (overlay) { mat.opacity = sel ? 0.55 : on ? 0.4 : 0; return; }
  mat.emissive.copy(sel ? HL_SEL : on ? HL : BLACK);
  mat.emissiveIntensity = sel ? 0.75 : 0.55;
}
function setHover(m) {
  if (m === hovered) return;
  if (hovered && hovered !== selected) paint(hovered, false);
  hovered = m;
  if (m && m !== selected) paint(m, true);
  canvas.style.cursor = m ? 'pointer' : 'grab';
  dirty = true;
}
function setSelected(m) {
  if (selected) paint(selected, selected === hovered);
  selected = m;
  if (m) paint(m, true, true);
  dirty = true;
}

function counts(list) {
  const c = { free: 0, reserved: 0, sold: 0 };
  list.forEach(a => c[a.status]++);
  return c;
}
function showTip(m, x, y) {
  if (!m) { tip.style.opacity = 0; return; }
  const { tower, floor } = m.userData;
  const list = getFloor(tower, floor);
  const c = counts(list);
  const minPrice = Math.min(...list.filter(a => a.status === 'free').map(a => a.price));
  tip.innerHTML = `<b>Этаж ${floor}</b> · Башня ${tower}<br>
    Свободно: <b style="font-size:14px">${c.free}</b> из ${list.length}${c.free ? ` · от $${fmt(minPrice)}` : ''}
    <div class="bar">${list.map(a => `<i style="background:${STATUS[a.status].color}"></i>`).join('')}</div>`;
  const r = canvas.getBoundingClientRect();
  const flip = x > r.width - 240;
  tip.style.left = x + 'px'; tip.style.top = y + 'px';
  tip.style.transform = flip ? 'translate(calc(-100% - 14px),-50%)' : 'translate(14px,-50%)';
  tip.style.opacity = 1;
}

function pick() {
  if (!ptrEvent) return;
  const r = canvas.getBoundingClientRect();
  const x = ptrEvent.clientX - r.left, y = ptrEvent.clientY - r.top;
  ptr.set((x / r.width) * 2 - 1, -(y / r.height) * 2 + 1);
  ray.setFromCamera(ptr, camera);
  const hit = ray.intersectObjects(floorMeshes, false)[0];
  setHover(hit ? hit.object : null);
  showTip(hovered, x, y);
  ptrEvent = null;
}

let downAt = null;
const stopIntro = () => { controls.autoRotate = false; $('#hint').style.opacity = 0; };
canvas.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') ptrEvent = e; });
canvas.addEventListener('pointerleave', () => { setHover(null); showTip(null); });
canvas.addEventListener('pointerdown', e => { downAt = [e.clientX, e.clientY]; stopIntro(); });
canvas.addEventListener('pointerup', e => {
  if (!downAt || Math.hypot(e.clientX - downAt[0], e.clientY - downAt[1]) > 6) return;
  ptrEvent = e; pick();
  if (hovered) openFloor(hovered.userData.tower, hovered.userData.floor);
  if (e.pointerType !== 'mouse') { setTimeout(() => { setHover(null); showTip(null); }, 1200); }
});
controls.addEventListener('change', () => (dirty = true));

// Анимация камеры к башне
let fly = null;
function focusTower(id) {
  const t = TOWERS.find(t => t.id === id);
  const h = 5 + t.floors * FLOOR_H;
  fly = {
    t0: performance.now(), d: 900,
    fromT: controls.target.clone(), toT: new THREE.Vector3(t.x, h * 0.5, t.z),
    fromP: camera.position.clone(), toP: new THREE.Vector3(t.x + 55, h * 0.7, t.z + 75),
  };
  stopIntro();
  document.querySelectorAll('#towerSwitch button').forEach(b => b.classList.toggle('on', b.dataset.t === id));
}
$('#towerSwitch').innerHTML = TOWERS.map(t => {
  let free = 0;
  for (let f = 1; f <= t.floors; f++) free += counts(getFloor(t.id, f)).free;
  return `<button data-t="${t.id}">${t.name}<small>${t.floors} этажей · свободно ${free}</small></button>`;
}).join('');
$('#towerSwitch').addEventListener('click', e => { const b = e.target.closest('button'); if (b) focusTower(b.dataset.t); });

function resize() {
  const w = canvas.clientWidth, h = canvas.clientHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.fov = w < 700 ? 52 : 38;
  camera.updateProjectionMatrix();
  dirty = true;
}
new ResizeObserver(resize).observe(canvas);

// Рендер только когда нужно (экономит батарею и CPU)
let visible = true;
new IntersectionObserver(([e]) => (visible = e.isIntersecting)).observe(canvas);
function loop(now) {
  requestAnimationFrame(loop);
  if (!visible || walkActive) return;
  if (fly) {
    const k = Math.min(1, (now - fly.t0) / fly.d), s = k * k * (3 - 2 * k);
    controls.target.lerpVectors(fly.fromT, fly.toT, s);
    camera.position.lerpVectors(fly.fromP, fly.toP, s);
    if (k === 1) fly = null;
    dirty = true;
  }
  if (controls.update()) dirty = true;
  if (controls.autoRotate) dirty = true;
  pick();
  if (dirty) { renderer.render(scene, camera); dirty = false; }
}
requestAnimationFrame(loop);
requestAnimationFrame(() => $('#loader').classList.add('done'));

/* ---------------- ПАНЕЛЬ ЭТАЖА ---------------- */
const panel = $('#floorPanel');
let cur = { tower: 'A', floor: 1 }, filter = 'all', curApt = null;

function openFloor(tower, floor) {
  const t = TOWERS.find(t => t.id === tower);
  floor = Math.max(1, Math.min(t.floors, floor));
  cur = { tower, floor };
  $('#fpTower').textContent = t.name;
  $('#fpFloor').textContent = floor;
  drawPlan();
  closeCard();
  panel.classList.add('open'); panel.setAttribute('aria-hidden', 'false');
  setSelected(floorMeshes.find(m => m.userData.tower === tower && m.userData.floor === floor));
  history.replaceState(null, '', `#${tower}-${floor}`);
}
function closePanel() {
  panel.classList.remove('open'); panel.setAttribute('aria-hidden', 'true');
  setSelected(null);
  history.replaceState(null, '', location.pathname);
}
$('#fpClose').onclick = closePanel;
$('#fpUp').onclick = () => openFloor(cur.tower, cur.floor + 1);
$('#fpDown').onclick = () => openFloor(cur.tower, cur.floor - 1);
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !walkActive) closePanel(); });
$('#filters').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  filter = b.dataset.f;
  $('#filters').querySelectorAll('button').forEach(x => x.classList.toggle('on', x === b));
  applyFilter();
});
function applyFilter() {
  document.querySelectorAll('#floorPlan .apt').forEach(g => {
    const a = JSON.parse(g.dataset.a);
    const ok = filter === 'all' || (filter === 'free' ? a.status === 'free' : a.type === +filter);
    g.classList.toggle('dim', !ok);
  });
}

function wallLines(apt, parent, tf, stroke, sw) {
  for (const w of TEMPLATES[apt.type].walls) {
    const [x1, z1] = tf(w.a[0], w.a[1]), [x2, z2] = tf(w.b[0], w.b[1]);
    const len = Math.hypot(w.b[0] - w.a[0], w.b[1] - w.a[1]);
    let t = 0;
    const segs = [...w.doors, [len, len]];
    for (const [d0, d1] of segs) {
      if (d0 > t) {
        const p = s => [x1 + (x2 - x1) * s / len, z1 + (z2 - z1) * s / len];
        const [ax, az] = p(t), [bx, bz] = p(d0);
        svgEl('line', { x1: ax, y1: az, x2: bx, y2: bz, stroke, 'stroke-width': sw, 'stroke-linecap': 'square' }, parent);
      }
      t = d1;
    }
  }
}

function drawPlan() {
  const svg = $('#floorPlan');
  svg.innerHTML = '';
  const m = 0.8;
  svg.setAttribute('viewBox', `${-m} ${-m} ${BLD.w + 2 * m} ${BLD.d + 2 * m}`);
  svgEl('rect', { x: 0, y: 0, width: BLD.w, height: BLD.d, fill: '#f7f3ea', stroke: '#0f1b2d', 'stroke-width': 0.3 }, svg);
  svgEl('rect', { x: 0, y: BLD.aptD, width: BLD.w, height: BLD.corridor, fill: '#e9e1d1' }, svg);
  svgEl('text', { x: BLD.w / 2, y: BLD.aptD + 1.25, 'font-size': 0.6, 'text-anchor': 'middle', fill: '#6b7380', 'letter-spacing': 0.15 }, svg).textContent = 'КОРИДОР · ЛИФТЫ';
  // окна на фасадах
  for (let x = 1; x < BLD.w; x += 2) for (const y of [0, BLD.d]) svgEl('line', { x1: x - 0.6, y1: y, x2: x + 0.6, y2: y, stroke: '#7fa3c4', 'stroke-width': 0.35 }, svg);

  for (const a of getFloor(cur.tower, cur.floor)) {
    const g = svgEl('g', { class: 'apt', tabindex: 0, 'data-a': JSON.stringify({ id: a.id, status: a.status, type: a.type }) }, svg);
    const [x, y, w, h] = aptRect(a);
    svgEl('rect', { class: 'fill', x, y, width: w, height: h, fill: STATUS[a.status].color }, g);
    wallLines(a, g, (lx, lz) => toFloor(a, lx, lz), '#0f1b2d', 0.12);
    svgEl('rect', { class: 'edge', x, y, width: w, height: h, fill: 'none', stroke: '#0f1b2d', 'stroke-width': 0.18 }, g);
    const cy = y + h / 2;
    svgEl('text', { x: x + w / 2, y: cy - 0.2, 'font-size': 1.05, 'font-weight': 600, 'text-anchor': 'middle', fill: '#0f1b2d' }, g).textContent = `${a.type}к · ${a.area}`;
    svgEl('text', { x: x + w / 2, y: cy + 0.95, 'font-size': 0.62, 'text-anchor': 'middle', fill: '#1c2534' }, g).textContent = `№${a.num} · ${STATUS[a.status].label}`;
    g.addEventListener('click', () => openCard(a, g));
    g.addEventListener('keydown', e => { if (e.key === 'Enter') openCard(a, g); });
  }
  applyFilter();
}

function closeCard() { $('#aptCard').hidden = true; $('#aptEmpty').hidden = false; curApt = null; }
function openCard(a, g) {
  curApt = a;
  document.querySelectorAll('#floorPlan .apt').forEach(x => x.classList.toggle('sel', x === g));
  const t = TEMPLATES[a.type];
  $('#acType').textContent = typeName(a.type);
  $('#acNum').textContent = a.num;
  $('#acArea').textContent = a.area + ' м²';
  $('#acFloor').textContent = `${a.floor} / ${TOWERS.find(x => x.id === a.tower).floors}`;
  $('#acPrice').textContent = a.status === 'sold' ? '—' : '$' + fmt(a.price);
  const st = $('#acStatus'); st.textContent = STATUS[a.status].label; st.style.background = STATUS[a.status].color;
  drawMini($('#aptPlan'), a);
  $('#acRooms').innerHTML = t.rooms_.map(r => `<li>${r.n}<b>${((r.r[2] - r.r[0]) * (r.r[3] - r.r[1])).toFixed(1)} м²</b></li>`).join('');
  $('#formApt').value = `Башня ${a.tower}, кв. №${a.num}`;
  $('#aptCard').hidden = false; $('#aptEmpty').hidden = true;
  $('#aptCard').scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

const ROOM_FILL = { hall: '#efe7d6', bath: '#d7e6ef', kitchen: '#f3e2c4', living: '#f3e2c4', bed: '#e6edd9' };
export function drawMini(svg, a, opts = {}) {
  const t = TEMPLATES[a.type];
  svg.innerHTML = '';
  const m = 0.4;
  svg.setAttribute('viewBox', `${-m} ${-m} ${t.w + 2 * m} ${BLD.aptD + 2 * m}`);
  // фасад сверху — как на плане продаж
  const tf = (x, z) => [x, BLD.aptD - z];
  for (const r of t.rooms_) {
    const [x1, y1] = tf(r.r[0], r.r[3]);
    svgEl('rect', { x: x1, y: y1, width: r.r[2] - r.r[0], height: r.r[3] - r.r[1], fill: opts.dark ? 'rgba(255,255,255,.06)' : ROOM_FILL[r.t] }, svg);
    const [cx, cy] = tf((r.r[0] + r.r[2]) / 2, (r.r[1] + r.r[3]) / 2);
    svgEl('text', { x: cx, y: cy, 'font-size': 0.42, 'text-anchor': 'middle', fill: opts.dark ? '#e2c48f' : '#1c2534' }, svg).textContent = r.n;
  }
  wallLines(a, svg, tf, opts.dark ? '#f5f0e6' : '#0f1b2d', 0.1);
  svgEl('rect', { x: 0, y: 0, width: t.w, height: BLD.aptD, fill: 'none', stroke: opts.dark ? '#f5f0e6' : '#0f1b2d', 'stroke-width': 0.2 }, svg);
  svgEl('line', { x1: 0.3, y1: 0, x2: t.w - 0.3, y2: 0, stroke: '#7fa3c4', 'stroke-width': 0.22 }, svg);
  svgEl('line', { x1: 0.8, y1: BLD.aptD, x2: 1.7, y2: BLD.aptD, stroke: opts.dark ? '#16263d' : '#f5f0e6', 'stroke-width': 0.3 }, svg);
  return tf;
}

/* ---------------- ПРОГУЛКА ---------------- */
let walkActive = false;
$('#walkBtn').onclick = async () => {
  if (!curApt) return;
  const btn = $('#walkBtn'); btn.disabled = true; btn.textContent = 'Загрузка…';
  const { openWalk } = await import('./walk.js');
  walkActive = true;
  openWalk(curApt, () => { walkActive = false; dirty = true; });
  btn.disabled = false; btn.textContent = '🚶 Прогулка по квартире 3D';
};

/* ---------------- ПРОЧЕЕ ---------------- */
$('#phone').textContent = PROJECT.phone;
$('#yr').textContent = new Date().getFullYear();
document.querySelectorAll('[data-go]').forEach(a => a.addEventListener('click', e => {
  const id = a.dataset.go;
  if (id === 'genplan') { e.preventDefault(); scrollTo({ top: 0, behavior: 'smooth' }); }
  else if (panel.classList.contains('open')) closePanel();
}));
$('#form').addEventListener('submit', e => {
  e.preventDefault();
  $('#formOk').hidden = false;
  e.target.reset();
});
// Глубокая ссылка: #A-7 откроет этаж 7 башни A
const mm = location.hash.match(/^#([A-Z])-(\d+)$/);
if (mm && TOWERS.some(t => t.id === mm[1])) { stopIntro(); focusTower(mm[1]); openFloor(mm[1], +mm[2]); }
