// Прогулка от первого лица по квартире. Загружается только по кнопке (ленивая загрузка).
import * as THREE from 'three';
import { TEMPLATES, BLD, FLOOR_H, typeName } from './data.js';
import { drawMini } from './app.js';

const $ = s => document.querySelector(s);
const H = 2.85, EYE = 1.62, R = 0.28, IN = 0.12, EXT = 0.22, DOOR_H = 2.15;

const box = $('#walk'), canvas = $('#walkCanvas'), help = $('#walkHelp'), stickEl = $('#stick');
let renderer, scene, camera, colliders = [], rooms = [], apt, tpl, onClose, running = false;
let yaw = Math.PI, pitch = -0.05;
const pos = new THREE.Vector3();
const keys = {};

const MAT = {
  wall: new THREE.MeshLambertMaterial({ color: 0xf3eee4 }),
  ext: new THREE.MeshLambertMaterial({ color: 0xe8e1d3 }),
  ceil: new THREE.MeshLambertMaterial({ color: 0xffffff }),
  wood: new THREE.MeshLambertMaterial({ color: 0xb98d5e }),
  tile: new THREE.MeshLambertMaterial({ color: 0xd9e2e6 }),
  stone: new THREE.MeshLambertMaterial({ color: 0xd8cdb8 }),
  glass: new THREE.MeshPhysicalMaterial({ color: 0xbfd8ec, transparent: true, opacity: 0.18, roughness: 0.05, depthWrite: false }),
  frame: new THREE.MeshLambertMaterial({ color: 0x2b2f36 }),
  fabric: new THREE.MeshLambertMaterial({ color: 0x5d6b7d }),
  linen: new THREE.MeshLambertMaterial({ color: 0xf6f2ea }),
  gold: new THREE.MeshStandardMaterial({ color: 0xc8a46a, metalness: 0.7, roughness: 0.3 }),
  dark: new THREE.MeshLambertMaterial({ color: 0x3a3f47 }),
  white: new THREE.MeshLambertMaterial({ color: 0xfafafa }),
  rug: new THREE.MeshLambertMaterial({ color: 0x9c7b5b }),
  lamp: new THREE.MeshBasicMaterial({ color: 0xfff3d6 }),
  plant: new THREE.MeshLambertMaterial({ color: 0x4f7a4a, flatShading: true }),
};
const unitBox = new THREE.BoxGeometry(1, 1, 1);

// Коробка по углам: x0..x1, y0..y1, z0..z1
function block(x0, y0, z0, x1, y1, z1, mat, solid = true) {
  const m = new THREE.Mesh(unitBox, mat);
  m.scale.set(x1 - x0, y1 - y0, z1 - z0);
  m.position.set((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
  scene.add(m);
  if (solid && y0 < 1.0) colliders.push([Math.min(x0, x1), Math.min(z0, z1), Math.max(x0, x1), Math.max(z0, z1)]);
  return m;
}

// Стена вдоль оси с проёмами (doors: [[от,до]] вдоль стены)
function wall(a, b, doors, th, mat) {
  const horiz = a[1] === b[1];
  const len = horiz ? b[0] - a[0] : b[1] - a[1];
  const seg = (s0, s1, y0, y1, solid) => {
    if (s1 - s0 < 0.01) return;
    if (horiz) block(a[0] + s0, y0, a[1] - th / 2, a[0] + s1, y1, a[1] + th / 2, mat, solid);
    else block(a[0] - th / 2, y0, a[1] + s0, a[0] + th / 2, y1, a[1] + s1, mat, solid);
  };
  let t = 0;
  for (const [d0, d1] of [...doors, [len, len]]) {
    seg(t, d0, 0, H, true);
    if (d1 > d0) seg(d0, d1, DOOR_H, H, false); // перемычка над дверью
    t = d1;
  }
}

function furnish(r) {
  const [x0, z0, x1, z1] = r.r, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, W = x1 - x0, D = z1 - z0;
  switch (r.t) {
    case 'bed': {
      const bw = Math.min(1.6, W - 1.4), bz = cz + 0.2;
      block(cx - bw / 2, 0, bz - 1, cx + bw / 2, 0.45, bz + 1, MAT.linen);
      block(cx - bw / 2, 0, bz + 1, cx + bw / 2, 1.0, bz + 1.08, MAT.wood);
      block(cx - bw / 2 + 0.1, 0.45, bz + 0.6, cx + bw / 2 - 0.1, 0.58, bz + 0.95, MAT.white, false);
      block(cx - bw / 2 + 0.05, 0.45, bz - 0.95, cx + bw / 2 - 0.05, 0.5, bz + 0.2, MAT.fabric, false);
      block(x0 + 0.15, 0, z1 - 1.6, x0 + 0.65, 2.2, z1 - 0.2, MAT.wood); // шкаф
      break;
    }
    case 'living': {
      block(x1 - 0.65, 0, z0 + 0.2, x1 - 0.05, 0.9, z0 + 2.6, MAT.white); // кухня
      block(x1 - 0.65, 0.9, z0 + 0.2, x1 - 0.05, 0.94, z0 + 2.6, MAT.dark, false);
      block(x1 - 0.7, 0, z0 + 2.6, x1 - 0.05, 2.0, z0 + 3.3, MAT.dark); // холодильник
      block(x1 - 0.4, 1.5, z0 + 0.2, x1 - 0.05, 2.2, z0 + 2.6, MAT.wood, false);
      block(cx - 1.4, 0.005, cz - 0.6, cx + 0.6, 0.015, cz + 1.2, MAT.rug, false);
      block(cx - 1.3, 0, cz + 1.2, cx + 0.5, 0.75, cz + 1.95, MAT.fabric); // диван
      block(cx - 0.9, 0, cz + 0.1, cx + 0.1, 0.4, cz + 0.7, MAT.wood); // столик
      block(x0 + 0.1, 0, cz - 0.9, x0 + 0.5, 0.5, cz + 0.9, MAT.dark); // ТВ-тумба
      block(x0 + 0.1, 0.9, cz - 0.7, x0 + 0.14, 1.6, cz + 0.7, MAT.frame, false);
      plant(x1 - 0.5, z1 - 0.5);
      break;
    }
    case 'kitchen': {
      block(x0 + 0.05, 0, z0 + 0.3, x0 + 0.65, 0.9, z1 - 0.4, MAT.white);
      block(x0 + 0.05, 0.9, z0 + 0.3, x0 + 0.65, 0.94, z1 - 0.4, MAT.dark, false);
      block(x0 + 0.05, 0, z0 + 0.3, x0 + 0.7, 2.0, z0 + 0.95, MAT.dark);
      block(cx, 0, cz + 0.3, cx + 0.9, 0.75, cz + 1.2, MAT.wood); // стол
      break;
    }
    case 'bath': {
      block(x1 - 1.8, 0, z0 + 0.12, x1 - 0.1, 0.55, z0 + 0.87, MAT.white); // ванна
      block(x1 - 0.55, 0, z1 - 1.0, x1 - 0.1, 0.85, z1 - 0.3, MAT.white); // раковина
      block(x1 - 0.1, 1.1, z1 - 1.0, x1 - 0.07, 1.8, z1 - 0.3, MAT.gold, false); // зеркало
      break;
    }
    case 'hall': {
      block(x1 - 1.6, 0, z0 + 0.12, x1 - 0.2, 2.3, z0 + 0.7, MAT.wood); // шкаф
      break;
    }
  }
  // светильник
  block(cx - 0.25, H - 0.04, cz - 0.25, cx + 0.25, H - 0.01, cz + 0.25, MAT.lamp, false);
}

function plant(x, z) {
  block(x - 0.2, 0, z - 0.2, x + 0.2, 0.4, z + 0.2, MAT.dark);
  const p = new THREE.Mesh(new THREE.IcosahedronGeometry(0.45, 0), MAT.plant);
  p.position.set(x, 0.95, z); scene.add(p);
}

function cityView() {
  // Вид из окна: земля далеко внизу и силуэты города
  const drop = -apt.floor * FLOOR_H - 5;
  const g = new THREE.Mesh(new THREE.PlaneGeometry(2000, 2000), new THREE.MeshLambertMaterial({ color: 0x6f7d5a }));
  g.rotation.x = -Math.PI / 2; g.position.y = drop; scene.add(g);
  const n = 90, im = new THREE.InstancedMesh(unitBox, new THREE.MeshLambertMaterial({ color: 0xd9cfbd }), n);
  const m = new THREE.Matrix4(); let s = apt.floor * 13 + 3;
  const rnd = () => ((s = (s * 9301 + 49297) % 233280) / 233280);
  for (let i = 0; i < n; i++) {
    const ang = (rnd() - 0.5) * Math.PI * 1.4 + (apt.side === 'N' ? 0 : 0);
    const dist = 60 + rnd() * 380, h = 6 + rnd() * rnd() * 70, w = 10 + rnd() * 25;
    m.makeScale(w, h, w).setPosition(tpl.w / 2 + Math.sin(ang) * dist, drop + h / 2, BLD.aptD + Math.cos(ang) * dist);
    im.setMatrixAt(i, m);
  }
  scene.add(im);
  // купола Самарканда на горизонте
  const dome = new THREE.Mesh(new THREE.SphereGeometry(18, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshLambertMaterial({ color: 0x2f7fa6 }));
  dome.position.set(tpl.w / 2 - 120, drop + 30, BLD.aptD + 320); dome.scale.y = 1.4; scene.add(dome);
  const base = new THREE.Mesh(new THREE.CylinderGeometry(18, 18, 30, 16), MAT.stone);
  base.position.set(tpl.w / 2 - 120, drop + 15, BLD.aptD + 320); scene.add(base);
}

function build() {
  scene = new THREE.Scene();
  const sky = document.createElement('canvas'); sky.width = 2; sky.height = 256;
  const g = sky.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, '#5f8fc2'); gr.addColorStop(0.55, '#cfe0ee'); gr.addColorStop(1, '#f4e6cf');
  g.fillStyle = gr; g.fillRect(0, 0, 2, 256);
  const skyTex = new THREE.CanvasTexture(sky); skyTex.colorSpace = THREE.SRGBColorSpace;
  scene.background = skyTex;
  scene.fog = new THREE.Fog(0xdfe8ef, 150, 700);
  scene.add(new THREE.HemisphereLight(0xffffff, 0xd8cbb5, 1.6));
  const sun = new THREE.DirectionalLight(0xffe7c4, 1.6); sun.position.set(-4, 8, 14); scene.add(sun);
  scene.add(new THREE.AmbientLight(0xffffff, 0.35));

  colliders = [];
  const W = tpl.w, D = BLD.aptD;
  // полы по комнатам
  for (const r of tpl.rooms_) {
    const [x0, z0, x1, z1] = r.r;
    block(x0, -0.05, z0, x1, 0, z1, r.t === 'bath' ? MAT.tile : MAT.wood, false);
    furnish(r);
  }
  block(0, H, 0, W, H + 0.05, D, MAT.ceil, false);
  // наружные стены
  wall([0, 0], [W, 0], [], EXT, MAT.ext);
  block(0.8, 0, 0.11, 1.7, DOOR_H, 0.14, MAT.wood, false); // входная дверь
  block(1.55, 1.0, 0.14, 1.62, 1.04, 0.2, MAT.gold, false);
  wall([0, 0], [0, D], [], EXT, MAT.ext);
  wall([W, 0], [W, D], [], EXT, MAT.ext);
  // фасад: панорамное остекление
  block(0, 0, D - EXT / 2, W, 0.45, D + EXT / 2, MAT.ext);
  block(0, 2.65, D - EXT / 2, W, H, D + EXT / 2, MAT.ext, false);
  block(0, 0.45, D, W, 2.65, D + 0.01, MAT.glass);
  for (let x = 0; x <= W + 0.01; x += W / Math.round(W / 1.5)) block(x - 0.03, 0.45, D - 0.04, x + 0.03, 2.65, D + 0.04, MAT.frame, false);
  block(0, 1.05, D - 0.03, W, 1.08, D + 0.03, MAT.frame, false); // поручень
  // внутренние стены
  for (const w of tpl.walls) wall(w.a, w.b, w.doors, IN, MAT.wall);
  cityView();
}

/* ---- управление ---- */
function collide() {
  pos.x = Math.min(tpl.w - R, Math.max(R, pos.x));
  pos.z = Math.min(BLD.aptD - R, Math.max(R, pos.z));
  for (const [x0, z0, x1, z1] of colliders) {
    const cx = Math.max(x0, Math.min(pos.x, x1)), cz = Math.max(z0, Math.min(pos.z, z1));
    const dx = pos.x - cx, dz = pos.z - cz, d2 = dx * dx + dz * dz;
    if (d2 < R * R) {
      if (d2 > 1e-8) { const d = Math.sqrt(d2), k = (R - d) / d; pos.x += dx * k; pos.z += dz * k; }
      else { // центр внутри коробки — выталкиваем по кратчайшей оси
        const o = [[pos.x - x0 + R, -1, 0], [x1 - pos.x + R, 1, 0], [pos.z - z0 + R, 0, -1], [z1 - pos.z + R, 0, 1]].sort((a, b) => a[0] - b[0])[0];
        pos.x += o[1] * o[0]; pos.z += o[2] * o[0];
      }
    }
  }
}

const move = { x: 0, y: 0 }; // джойстик
let last = 0, mapDot, mapCone, tf;
function frame(now) {
  if (!running) return;
  requestAnimationFrame(frame);
  const dt = Math.min(0.05, (now - last) / 1000 || 0); last = now;
  let f = (keys.KeyW || keys.ArrowUp ? 1 : 0) - (keys.KeyS || keys.ArrowDown ? 1 : 0) + move.y;
  let s = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0) + move.x;
  if (keys.ArrowLeft) yaw += 1.8 * dt;
  if (keys.ArrowRight) yaw -= 1.8 * dt;
  const len = Math.hypot(f, s);
  if (len > 1) { f /= len; s /= len; }
  const sp = (keys.ShiftLeft || keys.ShiftRight ? 3.6 : 2.0) * dt;
  const sin = Math.sin(yaw), cos = Math.cos(yaw);
  pos.x += (-sin * f + cos * s) * sp;
  pos.z += (-cos * f - sin * s) * sp;
  collide();
  camera.position.set(pos.x, EYE, pos.z);
  camera.rotation.set(pitch, yaw, 0, 'YXZ');
  renderer.render(scene, camera);
  // мини-карта
  const [mx, my] = tf(pos.x, pos.z);
  mapDot.setAttribute('cx', mx); mapDot.setAttribute('cy', my);
  mapCone.setAttribute('transform', `translate(${mx} ${my}) rotate(${(yaw * 180) / Math.PI + 180})`);
  const room = tpl.rooms_.find(r => pos.x >= r.r[0] && pos.x <= r.r[2] && pos.z >= r.r[1] && pos.z <= r.r[3]);
  $('#wRoom').textContent = room ? room.n : '';
}

function resize() {
  if (!renderer) return;
  renderer.setSize(innerWidth, innerHeight, false);
  camera.aspect = innerWidth / innerHeight;
  camera.fov = innerWidth < innerHeight ? 85 : 70;
  camera.updateProjectionMatrix();
}

const look = (dx, dy, k) => {
  yaw -= dx * k; pitch = Math.max(-1.3, Math.min(1.3, pitch - dy * k));
};
let lookId = null, stickId = null, stickO = null, lastLook = null;
function onDown(e) {
  help.classList.add('hide');
  if (e.pointerType === 'mouse') {
    if (canvas.requestPointerLock && document.pointerLockElement !== canvas) {
      try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (_) {}
    }
    lookId = e.pointerId; lastLook = [e.clientX, e.clientY];
    return;
  }
  if (e.clientX < innerWidth / 2 && stickId === null) {
    stickId = e.pointerId; stickO = [e.clientX, e.clientY];
    stickEl.style.display = 'block'; stickEl.style.left = e.clientX + 'px'; stickEl.style.top = e.clientY + 'px';
  } else if (lookId === null) { lookId = e.pointerId; lastLook = [e.clientX, e.clientY]; }
}
function onMove(e) {
  if (document.pointerLockElement === canvas && e.pointerType === 'mouse') {
    if (Math.abs(e.movementX) < 250 && Math.abs(e.movementY) < 250) look(e.movementX, e.movementY, 0.0022); // браузеры иногда шлют скачок при захвате
    return;
  }
  if (e.pointerId === stickId) {
    let dx = e.clientX - stickO[0], dy = e.clientY - stickO[1];
    const l = Math.hypot(dx, dy), mx = 45;
    if (l > mx) { dx *= mx / l; dy *= mx / l; }
    stickEl.firstElementChild.style.transform = `translate(${dx}px,${dy}px)`;
    move.x = dx / mx; move.y = -dy / mx;
  } else if (e.pointerId === lookId && lastLook && (e.pointerType !== 'mouse' || e.buttons)) {
    look(e.clientX - lastLook[0], e.clientY - lastLook[1], 0.005);
    lastLook = [e.clientX, e.clientY];
  }
}
function onUp(e) {
  if (e.pointerId === stickId) { stickId = null; move.x = move.y = 0; stickEl.style.display = 'none'; stickEl.firstElementChild.style.transform = ''; }
  if (e.pointerId === lookId) { lookId = null; lastLook = null; }
}
const kd = e => {
  if (!running) return;
  if (e.code === 'Escape' && document.pointerLockElement !== canvas) { closeWalk(); return; }
  keys[e.code] = true;
  if (e.code.startsWith('Arrow') || e.code === 'Space') e.preventDefault();
};
const ku = e => { keys[e.code] = false; };

function closeWalk() {
  running = false;
  if (document.pointerLockElement) document.exitPointerLock();
  box.hidden = true;
  document.body.style.overflow = '';
  for (const k in keys) keys[k] = false;
  scene.traverse(o => { if (o.geometry && o.geometry !== unitBox) o.geometry.dispose(); });
  onClose && onClose();
}

let wired = false;
export function openWalk(a, cb) {
  apt = a; tpl = TEMPLATES[a.type]; onClose = cb;
  if (!renderer) {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
    renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5));
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    camera = new THREE.PerspectiveCamera(70, 1, 0.05, 1500);
  }
  if (!wired) {
    wired = true;
    canvas.addEventListener('pointerdown', onDown);
    addEventListener('pointermove', onMove);
    addEventListener('pointerup', onUp);
    addEventListener('pointercancel', onUp);
    addEventListener('keydown', kd);
    addEventListener('keyup', ku);
    addEventListener('resize', resize);
    help.addEventListener('click', e => { help.classList.add('hide'); onDown(e); });
    $('#walkClose').onclick = closeWalk;
    document.addEventListener('pointerlockchange', () => {
      if (running && !document.pointerLockElement && matchMedia('(hover:hover)').matches) help.classList.remove('hide');
    });
  }
  build();
  pos.set(1.25, EYE, 1.3); yaw = Math.PI; pitch = -0.05;
  $('#wTitle').textContent = `Кв. №${a.num} · ${typeName(a.type)}, ${a.area} м²`;
  // мини-карта с позицией
  const map = $('#walkMap');
  tf = drawMini(map, a, { dark: true });
  const NS = 'http://www.w3.org/2000/svg';
  mapCone = document.createElementNS(NS, 'path');
  mapCone.setAttribute('d', 'M0 0 L-0.7 -1.4 A1.6 1.6 0 0 1 0.7 -1.4 Z');
  mapCone.setAttribute('fill', 'rgba(226,196,143,.35)');
  mapDot = document.createElementNS(NS, 'circle');
  mapDot.setAttribute('r', 0.25); mapDot.setAttribute('fill', '#e2c48f');
  map.append(mapCone, mapDot);

  box.hidden = false;
  help.classList.remove('hide');
  document.body.style.overflow = 'hidden';
  resize();
  running = true; last = performance.now();
  requestAnimationFrame(frame);
}
