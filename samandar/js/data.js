// Данные проекта: башни, этажи, квартиры и шаблоны планировок.
// Все размеры в метрах. Чтобы поменять цены/статусы — правьте здесь.

export const PROJECT = {
  name: 'Samandar Towers',
  city: 'Самарканд',
  phone: '+998 (00) 000-00-00',
  pricePerM2: 780, // USD за м², базовая цена
  // Свою 3D-модель положите в samandar/assets/model.glb и поставьте enabled: true
  model: { enabled: false, url: './assets/model.glb', floors: 16 },
};

export const TOWERS = [
  { id: 'A', name: 'Башня A', floors: 16, x: -16, z: 0 },
  { id: 'B', name: 'Башня B', floors: 20, x: 16, z: -6 },
];

export const FLOOR_H = 3.2;
export const BLD = { w: 24, d: 17, aptD: 7.5, corridor: 2 };

// Шаблоны квартир. z=0 — входная сторона (коридор), z=aptD — фасад с окнами.
// walls: внутренние стены {a:[x,z], b:[x,z], doors:[[от,до]]} (расстояния вдоль стены)
export const TEMPLATES = {
  1: {
    rooms: 1, w: 6,
    rooms_: [
      { n: 'Прихожая', t: 'hall', r: [0, 0, 3.5, 3] },
      { n: 'Санузел', t: 'bath', r: [3.5, 0, 6, 3] },
      { n: 'Кухня', t: 'kitchen', r: [0, 3, 2.6, 7.5] },
      { n: 'Комната', t: 'bed', r: [2.6, 3, 6, 7.5] },
    ],
    walls: [
      { a: [0, 3], b: [6, 3], doors: [[0.9, 1.8], [2.8, 3.4]] },
      { a: [3.5, 0], b: [3.5, 3], doors: [[1.0, 1.8]] },
      { a: [2.6, 3], b: [2.6, 7.5], doors: [] },
    ],
  },
  2: {
    rooms: 2, w: 8,
    rooms_: [
      { n: 'Прихожая', t: 'hall', r: [0, 0, 4.5, 3] },
      { n: 'Санузел', t: 'bath', r: [4.5, 0, 8, 3] },
      { n: 'Спальня', t: 'bed', r: [0, 3, 3.5, 7.5] },
      { n: 'Кухня-гостиная', t: 'living', r: [3.5, 3, 8, 7.5] },
    ],
    walls: [
      { a: [0, 3], b: [8, 3], doors: [[1.0, 1.8], [3.8, 4.4]] },
      { a: [4.5, 0], b: [4.5, 3], doors: [[1.0, 1.8]] },
      { a: [3.5, 3], b: [3.5, 7.5], doors: [] },
    ],
  },
  3: {
    rooms: 3, w: 10,
    rooms_: [
      { n: 'Холл', t: 'hall', r: [0, 0, 7.2, 3] },
      { n: 'Санузел', t: 'bath', r: [7.2, 0, 10, 3] },
      { n: 'Спальня', t: 'bed', r: [0, 3, 3.3, 7.5] },
      { n: 'Детская', t: 'bed', r: [3.3, 3, 6.3, 7.5] },
      { n: 'Кухня-гостиная', t: 'living', r: [6.3, 3, 10, 7.5] },
    ],
    walls: [
      { a: [0, 3], b: [10, 3], doors: [[1.0, 1.8], [4.1, 4.9], [6.4, 7.1]] },
      { a: [7.2, 0], b: [7.2, 3], doors: [[1.0, 1.8]] },
      { a: [3.3, 3], b: [3.3, 7.5], doors: [] },
      { a: [6.3, 3], b: [6.3, 7.5], doors: [] },
    ],
  },
};

// Расстановка на этаже: север (фасад на z=0) и юг (фасад на z=BLD.d)
const NORTH = [3, 1, 2];
const SOUTH = [2, 1, 3];

export const STATUS = {
  free: { label: 'Свободна', color: '#3fa36b' },
  reserved: { label: 'Бронь', color: '#d9a441' },
  sold: { label: 'Продана', color: '#8a8f98' },
};

function rng(seed) {
  let s = seed >>> 0;
  return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
}

function area(t) {
  return t.rooms_.reduce((s, r) => s + (r.r[2] - r.r[0]) * (r.r[3] - r.r[1]), 0);
}

// Генерирует квартиры этажа с геометрией в координатах этажа (x: 0..w, z: 0..d)
function buildFloor(tower, floor) {
  const rand = rng(tower.id.charCodeAt(0) * 1000 + floor * 37);
  const list = [];
  let num = 1;
  const place = (types, side) => {
    let x = 0;
    for (const type of types) {
      const t = TEMPLATES[type];
      const ar = Math.round(area(t) * 1.08 * 10) / 10; // с учётом стен/балкона
      const r = rand();
      const sold = floor < 4 ? 0.65 : floor > 14 ? 0.25 : 0.45;
      const status = r < sold ? 'sold' : r < sold + 0.15 ? 'reserved' : 'free';
      const k = 1 + floor * 0.012 + (type === 3 ? 0.03 : 0);
      list.push({
        id: `${tower.id}-${floor}-${num}`,
        num: (floor * 100 + num),
        tower: tower.id, floor, type, side, x0: x, w: t.w,
        area: ar, status,
        price: Math.round(ar * PROJECT.pricePerM2 * k / 100) * 100,
      });
      num++; x += t.w;
    }
  };
  place(NORTH, 'N');
  place(SOUTH, 'S');
  return list;
}

const cache = new Map();
export function getFloor(towerId, floor) {
  const key = towerId + floor;
  if (!cache.has(key)) cache.set(key, buildFloor(TOWERS.find(t => t.id === towerId), floor));
  return cache.get(key);
}

// Перевод локальных координат квартиры в координаты плана этажа
export function toFloor(apt, lx, lz) {
  if (apt.side === 'N') return [apt.x0 + lx, BLD.aptD - lz];
  return [BLD.w - apt.x0 - lx, BLD.aptD + BLD.corridor + lz];
}

export function aptRect(apt) {
  const [x1, z1] = toFloor(apt, 0, 0);
  const [x2, z2] = toFloor(apt, apt.w, BLD.aptD);
  return [Math.min(x1, x2), Math.min(z1, z2), Math.abs(x2 - x1), Math.abs(z2 - z1)];
}

export const fmt = n => n.toLocaleString('ru-RU').replace(/,/g, ' ');
export const typeName = t => `${t}-комнатная`;
