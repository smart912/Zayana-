// Shared design system for the Zayana workshop decks (RTL Arabic, LAYOUT_WIDE)
const pptxgen = require("pptxgenjs");
const React = require("react");
const RDS = require("react-dom/server");
const sharp = require("sharp");
const FA = require("react-icons/fa");
const { applyTheme } = require("/root/.claude/skills/synced/59d3a558-a37d-4b1f-9bb1-843deafdc332_52af3e9f-4905-4fe1-aef6-e67a4ae72fa9/pptx/scripts/apply_theme.js");

const HEX = {
  dk1: "1D1D2B", lt1: "FFFFFF", dk2: "0B4A3A", lt2: "EEF8F3",
  green: "12A06B", red: "E63946", gold: "FFB703", blue: "1F7AE0", pink: "F25C9A", purple: "7B2CBF",
};
const THEME = {
  name: "Zayana Workshop",
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  colors: {
    dk1: HEX.dk1, lt1: HEX.lt1, dk2: HEX.dk2, lt2: HEX.lt2,
    accent1: HEX.green, accent2: HEX.red, accent3: HEX.gold, accent4: HEX.blue,
    accent5: HEX.pink, accent6: HEX.purple, hlink: HEX.blue, folHlink: HEX.purple,
  },
};
const FONT = "Arial";
const W = 13.333, H = 7.5, M = 0.6;

function newDeck(title) {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE";
  pres.rtlMode = true;
  pres.title = title;
  pres.author = "ورشة زيانه";
  pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
  const C = pres.SchemeColor;
  const ACC = [C.accent1, C.accent2, C.accent4, C.accent3, C.accent5, C.accent6];
  const ACCHEX = [HEX.green, HEX.red, HEX.blue, HEX.gold, HEX.pink, HEX.purple];

  // tassel dots motif (Zayana's colourful tassels)
  const dots = (x, y, s = 0.16) => [C.accent2, C.accent1, C.accent3].map((c, i) => ({
    ellipse: { x: x + i * (s + 0.08), y, w: s, h: s, fill: { color: c }, line: { color: c } },
  }));

  pres.defineSlideMaster({
    title: "CONTENT",
    background: { color: C.background1 },
    margin: [0.4, 0.6, 0.6, 0.6],
    objects: [
      ...dots(M, 6.98),
      { text: { text: "ورشة زيانه · من الفكرة إلى الإعلان", options: { x: 1.4, y: 6.86, w: 5, h: 0.4, fontFace: FONT, fontSize: 11, color: C.text2, align: "left", rtlMode: true } } },
      { placeholder: { options: { name: "title", type: "title", x: M, y: 0.4, w: W - 2 * M, h: 0.95, fontFace: FONT, fontSize: 34, bold: true, color: C.text1, align: "right", valign: "middle", rtlMode: true, margin: 0 }, text: "" } },
    ],
    slideNumber: { x: W - M - 0.6, y: 6.9, w: 0.6, h: 0.35, fontFace: FONT, fontSize: 11, color: C.text2, align: "right" },
  });

  pres.defineSlideMaster({
    title: "SECTION",
    background: { color: C.text2 },
    objects: [
      ...dots(M, 6.98),
      { placeholder: { options: { name: "title", type: "title", x: M, y: 2.55, w: 9.2, h: 1.3, fontFace: FONT, fontSize: 48, bold: true, color: C.background1, align: "right", valign: "middle", rtlMode: true, margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: M, y: 3.9, w: 9.2, h: 1.0, fontFace: FONT, fontSize: 22, color: C.accent3, align: "right", valign: "top", rtlMode: true, margin: 0 }, text: "" } },
    ],
    slideNumber: { x: W - M - 0.6, y: 6.9, w: 0.6, h: 0.35, fontFace: FONT, fontSize: 11, color: C.background1, align: "right" },
  });

  pres.defineSlideMaster({ title: "COVER", background: { color: C.text2 }, objects: [] });

  // ---------- helpers ----------
  const iconCache = {};
  async function icon(name, color = "FFFFFF") {
    const k = name + color;
    if (!iconCache[k]) {
      const svg = RDS.renderToStaticMarkup(React.createElement(FA[name], { size: 256, color: "#" + color }));
      const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
      iconCache[k] = "image/png;base64," + buf.toString("base64");
    }
    return iconCache[k];
  }
  const T = (s, text, o) => s.addText(text, { fontFace: FONT, rtlMode: true, align: "right", valign: "top", isTextBox: true, margin: 0, color: C.text1, fontSize: 16, ...o });

  async function iconCircle(s, x, y, d, name, color, iconColor = "FFFFFF") {
    s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color }, line: { color }, objectName: "icon-circle" });
    const p = d * 0.27;
    s.addImage({ data: await icon(name, iconColor), x: x + p, y: y + p, w: d - 2 * p, h: d - 2 * p });
  }

  function slide(master, sectionTitle, title, notes) {
    const s = pres.addSlide({ masterName: master, sectionTitle });
    if (title) s.addText(title, { placeholder: "title" });
    if (notes) s.addNotes(notes);
    return s;
  }

  async function section(sectionTitle, num, title, sub, iconName, colorIdx = 3, notes) {
    pres.addSection({ title: sectionTitle });
    const s = slide("SECTION", sectionTitle, title, notes);
    if (sub) s.addText(sub, { placeholder: "body" });
    const col = ACC[colorIdx];
    s.addShape(pres.shapes.OVAL, { x: 9.9, y: 1.9, w: 2.85, h: 2.85, fill: { color: col }, line: { color: col } });
    T(s, String(num), { x: 9.9, y: 2.35, w: 2.85, h: 1.3, fontSize: 80, bold: true, color: C.text2, align: "center", valign: "middle" });
    s.addImage({ data: await icon(iconName, HEX.dk2), x: 10.97, y: 3.7, w: 0.7, h: 0.7 });
    // decorative small circles
    s.addShape(pres.shapes.OVAL, { x: 9.3, y: 4.6, w: 0.5, h: 0.5, fill: { color: C.accent2 }, line: { color: C.accent2 } });
    s.addShape(pres.shapes.OVAL, { x: 12.3, y: 1.45, w: 0.35, h: 0.35, fill: { color: C.accent1 }, line: { color: C.accent1 } });
    return s;
  }

  // grid of cards, RTL (first item at the right)
  async function cards(s, items, { cols = 3, x0 = M, y0 = 1.6, w = W - 2 * M, h = 5.0, gap = 0.3, iconD = 0.7, titleSize = 19, bodySize = 15, fill = C.background2 } = {}) {
    const rows = Math.ceil(items.length / cols);
    const cw = (w - gap * (cols - 1)) / cols, ch = (h - gap * (rows - 1)) / rows;
    for (let i = 0; i < items.length; i++) {
      const it = items[i], r = Math.floor(i / cols), c = i % cols;
      const x = x0 + w - (c + 1) * cw - c * gap, y = y0 + r * (ch + gap);
      const col = it.color || ACC[i % ACC.length];
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h: ch, rectRadius: 0.15, fill: { color: fill }, line: { color: fill }, objectName: "card" });
      const pad = 0.25;
      const horiz = ch < 1.9; // compact: icon at right of title row
      if (horiz) {
        await iconCircle(s, x + cw - pad - iconD, y + (ch - iconD) / 2, iconD, it.icon, col);
        const tw = cw - 2 * pad - iconD - 0.2;
        T(s, it.title, { x: x + pad, y: y + 0.18, w: tw, h: 0.45, fontSize: titleSize, bold: true, valign: "middle" });
        if (it.body) T(s, it.body, { x: x + pad, y: y + 0.65, w: tw, h: ch - 0.8, fontSize: bodySize, color: C.text1 });
      } else {
        // centre the icon/title/body block vertically when the card is tall
        const ts = titleSize + 2, bs = bodySize + 2;
        const block = iconD + 0.15 + 0.55 + 1.4;
        const top = y + Math.max(pad, (ch - block) / 2);
        await iconCircle(s, x + cw - pad - iconD, top, iconD, it.icon, col);
        T(s, it.title, { x: x + pad, y: top + iconD + 0.15, w: cw - 2 * pad, h: 0.55, fontSize: ts, bold: true });
        if (it.body) T(s, it.body, { x: x + pad, y: top + iconD + 0.75, w: cw - 2 * pad, h: y + ch - (top + iconD + 0.85), fontSize: bs });
      }
    }
  }

  // numbered process flow, RTL with arrows
  async function flow(s, steps, { y = 1.9, h = 3.3, x0 = M, w = W - 2 * M, titleSize = 20, bodySize = 16 } = {}) {
    const n = steps.length, gap = 0.45;
    const cw = (w - gap * (n - 1)) / n;
    for (let i = 0; i < n; i++) {
      const st = steps[i], col = st.color || ACC[i % ACC.length];
      const x = x0 + w - (i + 1) * cw - i * gap;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h, rectRadius: 0.15, fill: { color: C.background2 }, line: { color: C.background2 } });
      const d = 0.85;
      s.addShape(pres.shapes.OVAL, { x: x + (cw - d) / 2, y: y - d / 2, w: d, h: d, fill: { color: col }, line: { color: C.background1, width: 3 } });
      T(s, String(i + 1), { x: x + (cw - d) / 2, y: y - d / 2, w: d, h: d, fontSize: 26, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, st.title, { x: x + 0.2, y: y + 0.6, w: cw - 0.4, h: 0.8, fontSize: titleSize, bold: true, align: "center", valign: "middle" });
      if (st.body) T(s, st.body, { x: x + 0.2, y: y + 1.45, w: cw - 0.4, h: h - 1.6, fontSize: bodySize, align: "center" });
      if (i < n - 1) s.addImage({ data: await icon("FaArrowLeft", HEX.gold), x: x - gap + 0.07, y: y + h / 2 - 0.15, w: 0.3, h: 0.3 });
    }
  }

  // placeholder frame for a video/image the user will generate
  async function mediaBox(s, { x, y, w, h, id, label, kind = "video", color }) {
    const col = color || (kind === "video" ? C.accent2 : kind === "audio" ? C.accent6 : C.accent4);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: C.background2 }, line: { color: col, width: 2, dashType: "dash" }, objectName: "media-placeholder-" + id });
    const d = Math.min(0.9, h * 0.35);
    const ic = kind === "video" ? "FaPlay" : kind === "audio" ? "FaMicrophone" : "FaImage";
    await iconCircle(s, x + (w - d) / 2, y + h / 2 - d - 0.05, d, ic, col);
    T(s, [{ text: id, options: { bold: true, breakLine: true } }, { text: label }], { x: x + 0.2, y: y + h / 2 + 0.1, w: w - 0.4, h: Math.max(0.6, h / 2 - 0.25), fontSize: h < 2.2 ? 12 : 14, align: "center", color: C.text2 });
  }

  // two-column comparison
  function compare(s, L, R, { y = 1.6, h = 5.0 } = {}) {
    const cw = (W - 2 * M - 0.4) / 2;
    [[R, M + cw + 0.4], [L, M]].forEach(([col, x]) => {
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: cw, h, rectRadius: 0.15, fill: { color: col.fill || C.background2 }, line: { color: col.fill || C.background2 } });
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: x + cw - 0.3 - 3.2, y: y + 0.3, w: 3.2, h: 0.6, rectRadius: 0.3, fill: { color: col.color }, line: { color: col.color } });
      T(s, col.tag, { x: x + cw - 0.3 - 3.2, y: y + 0.3, w: 3.2, h: 0.6, fontSize: 18, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, col.text, { x: x + 0.35, y: y + 1.15, w: cw - 0.7, h: h - 1.4, fontSize: col.size || 17, paraSpaceAfter: 8 });
    });
  }

  const bullets = (arr, o = {}) => arr.map((t, i) => ({ text: t, options: { bullet: { indent: 18 }, breakLine: i < arr.length - 1, ...o } }));

  async function save(file) {
    await pres.writeFile({ fileName: file });
    await applyTheme(file, THEME);
  }

  return { pres, C, ACC, ACCHEX, T, slide, section, cards, flow, mediaBox, compare, bullets, iconCircle, icon, save, dots };
}

module.exports = { newDeck, HEX, W, H, M, FONT };
