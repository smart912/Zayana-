const { HEX, W, M } = require("./lib");
const P = require("./prompts");
const all = [...P.day1, ...P.day2];
const pn = (...ids) => ids.map((id) => { const p = all.find((x) => x.id === id); return `[${p.id}] ${p.title}\nالأداة: ${p.tool}\nالإعدادات: ${p.settings}\nالبرومبت:\n${p.prompt}`; }).join("\n\n");
async function cover(d, dayLabel, dayTitle, iconName) {
  const { pres, C, T } = d;
  const s = pres.addSlide({ masterName: "COVER" });
  s.addShape(pres.shapes.OVAL, { x: -1.2, y: 3.6, w: 5.2, h: 5.2, fill: { color: C.accent1 }, line: { color: C.accent1 } });
  s.addShape(pres.shapes.OVAL, { x: 2.6, y: 0.7, w: 2.2, h: 2.2, fill: { color: C.accent2 }, line: { color: C.accent2 } });
  s.addShape(pres.shapes.OVAL, { x: 0.8, y: 0.9, w: 0.8, h: 0.8, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  s.addShape(pres.shapes.OVAL, { x: 4.4, y: 4.9, w: 0.55, h: 0.55, fill: { color: C.accent4 }, line: { color: C.accent4 } });
  s.addImage({ data: await d.icon(iconName, "FFFFFF"), x: 0.75, y: 5.0, w: 1.5, h: 1.5 });
  s.addImage({ data: await d.icon("FaFilm", "FFFFFF"), x: 3.25, y: 1.35, w: 0.9, h: 0.9 });
  T(s, "ورشة زيانه", { x: 5.3, y: 1.2, w: W - 5.3 - M, h: 1.4, fontSize: 66, bold: true, color: C.background1 });
  T(s, "من الفكرة إلى الإعلان بالذكاء الاصطناعي", { x: 5.3, y: 2.65, w: W - 5.3 - M, h: 0.7, fontSize: 26, color: C.background1 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: W - M - 5.6, y: 3.9, w: 5.6, h: 0.85, rectRadius: 0.42, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  T(s, dayLabel, { x: W - M - 5.6, y: 3.9, w: 5.6, h: 0.85, fontSize: 26, bold: true, color: C.text2, align: "center", valign: "middle" });
  T(s, dayTitle, { x: 5.3, y: 5.0, w: W - 5.3 - M, h: 0.7, fontSize: 22, color: C.accent3 });
  d.dots(W - M - 0.7, 6.6, 0.18).forEach((o) => s.addShape(pres.shapes.OVAL, o.ellipse));
  return s;
}

async function closing(d, title, lines, iconName) {
  const { pres, C, T } = d;
  pres.addSection({ title: "الختام" });
  const s = pres.addSlide({ masterName: "COVER", sectionTitle: "الختام" });
  s.addShape(pres.shapes.OVAL, { x: 1.0, y: 1.5, w: 4.2, h: 4.2, fill: { color: C.accent3 }, line: { color: C.accent3 } });
  s.addImage({ data: await d.icon(iconName, HEX.dk2), x: 2.25, y: 2.75, w: 1.7, h: 1.7 });
  s.addShape(pres.shapes.OVAL, { x: 4.6, y: 1.1, w: 0.7, h: 0.7, fill: { color: C.accent2 }, line: { color: C.accent2 } });
  s.addShape(pres.shapes.OVAL, { x: 0.7, y: 5.4, w: 0.5, h: 0.5, fill: { color: C.accent1 }, line: { color: C.accent1 } });
  T(s, title, { x: 6.0, y: 1.7, w: W - 6.0 - M, h: 1.3, fontSize: 48, bold: true, color: C.background1 });
  T(s, d.bullets(lines, { color: C.background1 }), { x: 6.0, y: 3.2, w: W - 6.0 - M, h: 2.6, fontSize: 20, paraSpaceAfter: 10 });
  return s;
}

module.exports = { cover, closing, pn };
