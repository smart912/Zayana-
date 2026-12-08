import * as THREE from 'three';
import { OrbitControls } from './vendor/OrbitControls.js';
import { CSS2DRenderer, CSS2DObject } from './vendor/CSS2DRenderer.js';

const GEO = window.OMAN_GEO, DATA = window.OMAN_DATA;
const TYPES = {
  heritage: { ar: 'أثري وتاريخي', c: '#b5651d' },
  nature:   { ar: 'طبيعة', c: '#1f8a4c' },
  tourism:  { ar: 'سياحي', c: '#1f6fb2' },
  new:      { ar: 'جديد', c: '#c8102e' },
};

// ── projection: lon/lat → world (x right = east, -z = north) ──
const LON0 = 56.4, LAT0 = 21.4, S = 10, KX = Math.cos(LAT0 * Math.PI / 180);
const px = lon => (lon - LON0) * S * KX;
const pz = lat => -(lat - LAT0) * S;
const toV = (lon, lat, y = 0) => new THREE.Vector3(px(lon), y, pz(lat));

// ── renderer / scene ──
const host = document.getElementById('scene');
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
host.appendChild(renderer.domElement);
const labelRenderer = new CSS2DRenderer({ element: document.getElementById('labels') });

const scene = new THREE.Scene();
scene.background = new THREE.Color('#0d2b3e');
scene.fog = new THREE.Fog('#0d2b3e', 160, 340);
const camera = new THREE.PerspectiveCamera(42, 1, 0.1, 1000);
const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.maxPolarAngle = Math.PI * 0.46;
controls.minDistance = 4; controls.maxDistance = 220;

scene.add(new THREE.HemisphereLight('#fff6e0', '#20435a', 1.6));
const sun = new THREE.DirectionalLight('#fff1d0', 2.2);
sun.position.set(-60, 120, 50); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -80, right: 80, top: 80, bottom: -80, far: 400 });
scene.add(sun);

// sea + a faint lat/lon grid
const sea = new THREE.Mesh(new THREE.CircleGeometry(400, 64),
  new THREE.MeshStandardMaterial({ color: '#14506e', roughness: .85, metalness: .1 }));
sea.rotation.x = -Math.PI / 2; sea.position.y = -0.05; sea.receiveShadow = true; scene.add(sea);
const grid = new THREE.GridHelper(400, 40, '#2c6f8f', '#1d5a78'); grid.position.y = -0.03;
grid.material.transparent = true; grid.material.opacity = .35; scene.add(grid);

// ── build wilayat meshes ──
function shapeFromRings(rings) {
  const toPts = r => r.map(([lon, lat]) => new THREE.Vector2(px(lon), -pz(lat)));
  const s = new THREE.Shape(toPts(rings[0]));
  rings.slice(1).forEach(h => s.holes.push(new THREE.Path(toPts(h))));
  return s;
}
function outline(polys, color, opacity) {
  const g = new THREE.Group();
  const mat = new THREE.LineBasicMaterial({ color, transparent: true, opacity });
  polys.forEach(rings => rings.forEach(r => {
    const pts = r.map(([lon, lat]) => toV(lon, lat));
    g.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), mat));
  }));
  return g;
}

const wilMeshes = {};   // key → mesh
const govWils = {};     // gov → [keys]
const pickables = [];
for (const [key, w] of Object.entries(GEO.wil)) {
  const shapes = w.poly.map(shapeFromRings);
  const geom = new THREE.ExtrudeGeometry(shapes, { depth: 1, bevelEnabled: false });
  geom.rotateX(-Math.PI / 2);
  const gov = DATA.govs[w.gov];
  const mat = new THREE.MeshStandardMaterial({ color: gov.color, roughness: .7, metalness: .05, transparent: true });
  const m = new THREE.Mesh(geom, mat);
  m.castShadow = m.receiveShadow = true;
  const edge = outline(w.poly, '#ffffff', 0); edge.position.y = 1.004; m.add(edge);
  m.userData = { key, gov: w.gov, edge, h: .8, y: 0, color: new THREE.Color(gov.color), op: 1 };
  m.scale.y = .8;
  scene.add(m); wilMeshes[key] = m; pickables.push(m);
  (govWils[w.gov] ||= []).push(key);
}
// governorate outlines (dissolved)
const govLines = {};
for (const [g, info] of Object.entries(GEO.gov)) {
  const o = outline(info.poly, '#fff8e6', .9); o.userData = { y: .82 }; o.position.y = .82;
  scene.add(o); govLines[g] = o;
}
// per-wilayat shades inside a governorate
for (const [g, keys] of Object.entries(govWils)) {
  keys.sort((a, b) => GEO.wil[a].c[1] - GEO.wil[b].c[1]);
  keys.forEach((k, i) => {
    const c = new THREE.Color(DATA.govs[g].color), hsl = {};
    c.getHSL(hsl);
    c.setHSL((hsl.h + (i % 2 ? .03 : -.03) + 1) % 1, Math.min(1, hsl.s * .9 + .05), .32 + .36 * ((i * 0.618) % 1));
    wilMeshes[k].userData.shade = c;
  });
}

// ── labels ──
function makeLabel(text, cls, pos) {
  const div = document.createElement('div'); div.className = 'lbl ' + cls; div.textContent = text;
  const o = new CSS2DObject(div); o.position.copy(pos); scene.add(o); return o;
}
const govLabels = {}, wilLabels = {};
const LABEL_NUDGE = { buraimi: [-0.35, -0.15], north_batinah: [0.25, 0.1] }; // keep northern labels from overlapping
for (const [g, info] of Object.entries(GEO.gov)) {
  const [dx, dy] = LABEL_NUDGE[g] || [0, 0];
  govLabels[g] = makeLabel(DATA.govs[g].ar.replace('محافظة ', ''), 'gov', toV(info.c[0] + dx, info.c[1] + dy, 2.2));
}
for (const [k, w] of Object.entries(GEO.wil)) { wilLabels[k] = makeLabel(wilName(k), '', toV(...w.c, 2)); wilLabels[k].visible = false; }

function wilName(k) { return DATA.wil[k]?.ar || k; }
function places(k) { return DATA.wil[k]?.places || []; }

// ── place pins ──
const pinGroup = new THREE.Group(); scene.add(pinGroup);
let pins = [];
function clearPins() { pins.forEach(p => { p.label.removeFromParent(); }); pinGroup.clear(); pins = []; }
let pinScale = 1;
function addPins(list, baseY) {
  clearPins();
  list.forEach((p, i) => {
    const col = TYPES[p.t].c;
    const g = new THREE.Group();
    const stick = new THREE.Mesh(new THREE.CylinderGeometry(.03, .03, 1.2, 8), new THREE.MeshStandardMaterial({ color: '#f5f0e6' }));
    stick.position.y = .6;
    const head = new THREE.Mesh(new THREE.SphereGeometry(.2, 20, 16), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: .35 }));
    head.position.y = 1.3; head.castShadow = true;
    g.add(stick, head);
    g.position.copy(toV(p.ll[1], p.ll[0], baseY));
    g.userData = { place: p, i, head };
    head.userData = { pin: g };
    pinGroup.add(g);
    const div = document.createElement('div'); div.className = 'lbl place'; div.style.setProperty('--c', col); div.textContent = p.n;
    const label = new CSS2DObject(div); label.position.set(0, 1.6, 0); g.add(label);
    g.userData.label = label; g.label = label; g.scale.setScalar(.001);
    g.userData.s = pinScale; pins.push(g);
  });
}

// ── camera flights ──
let fly = null;
function flyTo(box3, { tilt = .9, pad = 1.25 } = {}) {
  const c = box3.getCenter(new THREE.Vector3()), size = box3.getSize(new THREE.Vector3());
  const r = Math.max(size.x, size.z * 1.15, 1.5) * pad;
  const dist = r / Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) * (camera.aspect < 1 ? .72 / camera.aspect : .62);
  const narrow = innerWidth > 700 ? 1 : 0;
  // shift target a bit to the panel side so the region isn't hidden under it
  const shift = narrow ? r * .35 : 0;
  const target = c.clone(); target.x += shift; if (!narrow) target.z += r * .45;
  const pos = target.clone().add(new THREE.Vector3(0, dist * Math.sin(tilt), dist * Math.cos(tilt)));
  fly = { t: 0, p0: camera.position.clone(), q0: controls.target.clone(), p1: pos, q1: target };
}
function boxOf(keys) { const b = new THREE.Box3(); keys.forEach(k => b.expandByObject(wilMeshes[k])); b.max.y = b.min.y = 0; return b; }

// ── state ──
const state = { level: 'oman', gov: null, wil: null, filter: null, hoverGov: null, hoverWil: null, activePin: null };

function applyStyle() {
  for (const m of Object.values(wilMeshes)) {
    const u = m.userData; let h = .8, y = 0, op = 1, col = DATA.govs[u.gov].color, edge = 0;
    if (state.level === 'oman') {
      if (state.hoverGov === u.gov) { y = .6; h = 1.1; }
    } else {
      const inGov = u.gov === state.gov;
      if (!inGov) { h = .25; op = .45; col = '#8a8174'; }
      else {
        col = u.shade; edge = .65; h = .9;
        if (state.level === 'gov' && state.hoverWil === u.key) { h = 1.6; }
        if (state.level === 'wil') {
          if (u.key === state.wil) { h = 1.2; edge = 1; }
          else { h = .5; col = u.shade.clone().lerp(new THREE.Color('#4a443d'), .7); }
        }
      }
    }
    u.h = h; u.y = y; u.op = op; u.color = new THREE.Color(col); u.edgeOp = edge;
  }
  for (const [g, o] of Object.entries(govLines)) {
    o.visible = state.level === 'oman' || g === state.gov;
    o.userData.y = state.level === 'oman' ? (state.hoverGov === g ? 1.72 : .82) : (g === state.gov ? (state.level === 'wil' ? .52 : .92) : .26);
  }
  for (const [g, l] of Object.entries(govLabels)) l.visible = state.level === 'oman';
  for (const [k, l] of Object.entries(wilLabels)) {
    const u = wilMeshes[k].userData;
    l.visible = state.level === 'gov' && u.gov === state.gov;
    l.position.y = (state.hoverWil === k ? 1.6 : .9) + .4;
  }
}

// ── panel ──
const $ = id => document.getElementById(id);
function crumbs() {
  const c = $('crumbs'); c.innerHTML = '';
  const add = (text, fn) => { const b = document.createElement('button'); b.textContent = text; if (fn) b.onclick = fn; c.append(b); };
  const sep = () => { const s = document.createElement('span'); s.textContent = '‹'; c.append(s); };
  add('🇴🇲 عُمان', state.level !== 'oman' ? goOman : null);
  if (state.gov) { sep(); add(DATA.govs[state.gov].ar.replace('محافظة ', ''), state.level === 'wil' ? () => goGov(state.gov) : null); }
  if (state.wil) { sep(); add(wilName(state.wil)); }
}
function item({ title, meta, text, color, tag, onClick, onHover, data }) {
  const b = document.createElement('button'); b.className = 'item'; if (color) b.style.setProperty('--c', color);
  b.innerHTML = `${meta ? `<span class="meta">${meta}</span>` : ''}<b>${title}</b>${tag ? `<span class="tag" style="--c:${tag.c}">${tag.ar}</span>` : ''}${text ? `<p>${text}</p>` : ''}`;
  b.onclick = onClick; if (onHover) { b.onmouseenter = () => onHover(true); b.onmouseleave = () => onHover(false); }
  if (data) b.dataset.k = data;
  $('list').append(b); return b;
}
function renderChips(list) {
  const c = $('chips'); c.innerHTML = '';
  if (!list) return;
  const counts = {}; list.forEach(p => counts[p.t] = (counts[p.t] || 0) + 1);
  const mk = (key, label, col) => {
    const b = document.createElement('button'); b.className = 'chip' + (state.filter === key ? ' on' : '');
    b.style.setProperty('--c', col); b.innerHTML = (key ? '<i></i>' : '') + label;
    b.onclick = () => { state.filter = key; renderPanel(); refreshPins(); }; c.append(b);
  };
  mk(null, `الكل (${list.length})`, '#2b2118');
  Object.entries(TYPES).forEach(([k, t]) => counts[k] && mk(k, `${t.ar} (${counts[k]})`, t.c));
}
const NOTE = `آخر تحديث للبيانات: ${DATA.updated}. مواقع الدبابيس تقريبية. الحدود من <a href="https://www.geoboundaries.org" target="_blank" rel="noopener">geoBoundaries</a>، وحدود ولايتي الجبل الأخضر وسناو (استُحدثتا سنة 2022) تقريبية.`;
function renderPanel() {
  $('list').innerHTML = ''; $('note').innerHTML = NOTE;
  if (state.level === 'oman') {
    $('ptitle').textContent = 'سلطنة عُمان';
    $('pabout').textContent = '11 محافظة و63 ولاية. اختر محافظة من الخريطة أو من القائمة.';
    renderChips(null);
    Object.entries(DATA.govs).forEach(([g, info]) => item({
      title: info.ar, meta: `${govWils[g].length} ولايات`, text: info.about, color: info.color, data: g,
      onClick: () => goGov(g), onHover: on => { state.hoverGov = on ? g : null; applyStyle(); },
    }));
  } else if (state.level === 'gov') {
    const info = DATA.govs[state.gov];
    $('ptitle').textContent = info.ar; $('pabout').textContent = info.about;
    renderChips(null);
    govWils[state.gov].slice().sort((a, b) => wilName(a).localeCompare(wilName(b), 'ar')).forEach(k => {
      const ps = places(k);
      item({ title: 'ولاية ' + wilName(k), meta: `${ps.length} أماكن`, color: info.color, data: k,
        text: ps.slice(0, 3).map(p => p.n).join(' · '),
        onClick: () => goWil(k), onHover: on => { state.hoverWil = on ? k : null; applyStyle(); } });
    });
  } else {
    const all = places(state.wil);
    $('ptitle').textContent = 'ولاية ' + wilName(state.wil);
    $('pabout').textContent = `${DATA.govs[state.gov].ar}${GEO.wil[state.wil].approx ? ' · ولاية استُحدثت سنة 2022' : ''}`;
    renderChips(all);
    filtered().forEach(p => item({ title: p.n, text: p.d, color: TYPES[p.t].c, tag: TYPES[p.t], data: p.n,
      onClick: () => focusPin(p) }));
  }
  crumbs();
}
const filtered = () => places(state.wil).filter(p => !state.filter || p.t === state.filter);
function refreshPins() {
  if (state.level !== 'wil') { clearPins(); return; }
  addPins(filtered(), 1.2);
}

// ── navigation ──
function goOman() {
  Object.assign(state, { level: 'oman', gov: null, wil: null, filter: null, hoverWil: null, activePin: null });
  applyStyle(); renderPanel(); refreshPins();
  flyTo(boxOf(Object.keys(wilMeshes)), { tilt: 1.0, pad: .82 });
}
function goGov(g) {
  Object.assign(state, { level: 'gov', gov: g, wil: null, filter: null, hoverGov: null, hoverWil: null, activePin: null });
  applyStyle(); renderPanel(); refreshPins();
  flyTo(boxOf(govWils[g]), { tilt: .95, pad: 1.1 });
}
function wilBox(k) { const b = boxOf([k]); places(k).forEach(p => b.expandByPoint(toV(p.ll[1], p.ll[0]))); return b; }
function goWil(k) {
  const g = GEO.wil[k].gov;
  Object.assign(state, { level: 'wil', gov: g, wil: k, filter: null, hoverGov: null, hoverWil: null, activePin: null });
  const sz = wilBox(k).getSize(new THREE.Vector3()); pinScale = THREE.MathUtils.clamp(Math.max(sz.x, sz.z) / 9, .35, 1.6);
  applyStyle(); renderPanel(); refreshPins();
  flyTo(wilBox(k), { tilt: .9, pad: 1.5 });
}
function focusPin(p) {
  const pin = pins.find(x => x.userData.place === p); if (!pin) return;
  state.activePin = pin;
  pins.forEach(x => x.label.element.classList.toggle('active', x === pin));
  document.querySelectorAll('#list .item').forEach(e => e.classList.toggle('active', e.dataset.k === p.n));
  document.querySelector(`#list .item.active`)?.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  const c = pin.position.clone(), r = 2.2 * pinScale; const b = new THREE.Box3(c.clone().addScalar(-r), c.clone().addScalar(r));
  flyTo(b, { tilt: .8, pad: 1.4 });
}

// ── search ──
const index = [];
for (const [k] of Object.entries(GEO.wil)) {
  index.push({ label: 'ولاية ' + wilName(k), sub: DATA.govs[GEO.wil[k].gov].ar, go: () => goWil(k) });
  places(k).forEach(p => index.push({ label: p.n, sub: 'ولاية ' + wilName(k), go: () => { goWil(k); setTimeout(() => focusPin(p), 50); } }));
}
Object.entries(DATA.govs).forEach(([g, i]) => index.push({ label: i.ar, sub: 'محافظة', go: () => goGov(g) }));
const norm = s => s.replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/ال/g, '').toLowerCase();
$('search').addEventListener('input', e => {
  const q = norm(e.target.value.trim()), r = $('results');
  if (!q) { r.style.display = 'none'; return; }
  const hits = index.filter(x => norm(x.label).includes(q)).slice(0, 12);
  r.innerHTML = ''; r.style.display = hits.length ? 'block' : 'none';
  hits.forEach(h => { const b = document.createElement('button'); b.innerHTML = `${h.label} <small>· ${h.sub}</small>`;
    b.onclick = () => { h.go(); r.style.display = 'none'; e.target.value = ''; }; r.append(b); });
});
$('toggle').onclick = () => $('panel').classList.toggle('collapsed');

// ── picking ──
const ray = new THREE.Raycaster(), mouse = new THREE.Vector2();
let downAt = null;
function pick(ev) {
  const r = renderer.domElement.getBoundingClientRect();
  mouse.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(mouse, camera);
  const heads = pins.map(p => p.userData.head);
  const hp = ray.intersectObjects(heads)[0]; if (hp) return { pin: hp.object.userData.pin };
  const h = ray.intersectObjects(pickables)[0]; return h ? { mesh: h.object } : {};
}
const tip = $('tip');
renderer.domElement.addEventListener('pointermove', ev => {
  const { mesh, pin } = pick(ev);
  let text = '';
  if (pin) text = pin.userData.place.n;
  else if (mesh) {
    const u = mesh.userData;
    if (state.level === 'oman') { if (state.hoverGov !== u.gov) { state.hoverGov = u.gov; applyStyle(); } text = DATA.govs[u.gov].ar; }
    else if (u.gov === state.gov) {
      if (state.level === 'gov' && state.hoverWil !== u.key) { state.hoverWil = u.key; applyStyle(); }
      text = 'ولاية ' + wilName(u.key);
    } else text = DATA.govs[u.gov].ar;
  } else if (state.hoverGov || state.hoverWil) { state.hoverGov = state.hoverWil = null; applyStyle(); }
  renderer.domElement.style.cursor = text ? 'pointer' : 'grab';
  tip.style.display = text ? 'block' : 'none'; tip.textContent = text;
  tip.style.left = ev.clientX + 14 + 'px'; tip.style.top = ev.clientY + 14 + 'px';
});
renderer.domElement.addEventListener('pointerdown', ev => downAt = [ev.clientX, ev.clientY]);
renderer.domElement.addEventListener('pointerup', ev => {
  if (!downAt || Math.hypot(ev.clientX - downAt[0], ev.clientY - downAt[1]) > 6) return;
  const { mesh, pin } = pick(ev);
  if (pin) return focusPin(pin.userData.place);
  if (!mesh) return state.level === 'wil' ? goGov(state.gov) : state.level === 'gov' ? goOman() : null;
  const u = mesh.userData;
  if (state.level === 'oman' || u.gov !== state.gov) goGov(u.gov);
  else if (u.key !== state.wil) goWil(u.key);
});
addEventListener('keydown', e => { if (e.key === 'Escape') state.level === 'wil' ? goGov(state.gov) : goOman(); });

// ── loop ──
function resize() {
  const w = innerWidth, h = innerHeight;
  renderer.setSize(w, h); labelRenderer.setSize(w, h);
  camera.aspect = w / h; camera.updateProjectionMatrix();
}
addEventListener('resize', resize); resize();
camera.position.set(0, 160, 120); controls.target.set(0, 0, 0);

const clock = new THREE.Clock();
function tick() {
  const dt = Math.min(clock.getDelta(), .05), k = 1 - Math.pow(.0015, dt), t = clock.elapsedTime;
  for (const m of Object.values(wilMeshes)) {
    const u = m.userData;
    m.scale.y += (u.h - m.scale.y) * k; m.position.y += (u.y - m.position.y) * k;
    m.material.color.lerp(u.color, k); m.material.opacity += (u.op - m.material.opacity) * k;
    m.material.depthWrite = m.material.opacity > .95;
    const em = u.edge.children[0]?.material; if (em) em.opacity += ((u.edgeOp || 0) - em.opacity) * k;
  }
  for (const o of Object.values(govLines)) o.position.y += (o.userData.y - o.position.y) * k;
  pins.forEach((p, i) => {
    const s = p.scale.x + (p.userData.s - p.scale.x) * k; p.scale.setScalar(s);
    p.userData.head.position.y = 1.3 + Math.sin(t * 2 + i) * .08 + (p === state.activePin ? .25 : 0);
  });
  if (fly) {
    fly.t = Math.min(1, fly.t + dt / 1.1); const e = fly.t < .5 ? 4 * fly.t ** 3 : 1 - (-2 * fly.t + 2) ** 3 / 2;
    camera.position.lerpVectors(fly.p0, fly.p1, e); controls.target.lerpVectors(fly.q0, fly.q1, e);
    if (fly.t === 1) fly = null;
  }
  controls.update();
  renderer.render(scene, camera); labelRenderer.render(scene, camera);
  requestAnimationFrame(tick);
}
goOman(); tick();
window.__oman = { goGov, goWil, goOman, state };
