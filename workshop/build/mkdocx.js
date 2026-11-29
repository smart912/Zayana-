// Builds the prompts Word file from prompts.js
const fs = require("fs");
const path = require("path");
const { Document, Packer, Paragraph, TextRun, AlignmentType, BorderStyle, ShadingType, LevelFormat, PageBreak } = require("docx");
const P = require("./prompts");

const AR = (text, o = {}) => new TextRun({ text, font: "Arial", rightToLeft: true, size: 24, ...o });
const rtl = (children, o = {}) => new Paragraph({ bidirectional: true, alignment: AlignmentType.RIGHT, spacing: { after: 80 }, children, ...o });
const GREEN = "0B4A3A", RED = "E63946", GOLD = "B57F00";

function item(p) {
  const out = [
    rtl([AR(`${p.id} · ${p.title}`, { bold: true, size: 30, color: GREEN })], { heading: "Heading2", spacing: { before: 280, after: 100 }, keepNext: true }),
    rtl([AR("الأداة: ", { bold: true }), AR(p.tool)], { keepNext: true }),
    rtl([AR("الإعدادات: ", { bold: true }), AR(p.settings)], { keepNext: true }),
    rtl([AR("ليش: ", { bold: true }), AR(p.why)], { keepNext: true }),
  ];
  const isAr = /[؀-ۿ]/.test(p.prompt.slice(0, 20));
  p.prompt.split("\n").forEach((line, i, arr) => {
    out.push(new Paragraph({
      bidirectional: isAr,
      alignment: isAr ? AlignmentType.RIGHT : AlignmentType.LEFT,
      shading: { type: ShadingType.CLEAR, color: "auto", fill: "EEF8F3" },
      border: { left: { style: BorderStyle.SINGLE, size: 6, color: "12A06B", space: 8 }, right: { style: BorderStyle.SINGLE, size: 6, color: "12A06B", space: 8 }, top: i === 0 ? { style: BorderStyle.SINGLE, size: 6, color: "12A06B", space: 6 } : undefined, bottom: i === arr.length - 1 ? { style: BorderStyle.SINGLE, size: 6, color: "12A06B", space: 6 } : undefined },
      spacing: { before: i === 0 ? 120 : 0, after: i === arr.length - 1 ? 200 : 0, line: 300 },
      keepLines: true, keepNext: i < arr.length - 1,
      children: [new TextRun({ text: line, font: isAr ? "Arial" : "Calibri", size: isAr ? 26 : 22, rightToLeft: isAr })],
    }));
  });
  return out;
}

const doc = new Document({
  creator: "ورشة زيانه",
  title: "برومبتات ورشة زيانه",
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: "Arial", size: 40, bold: true, color: RED }, paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: "Arial", size: 30, bold: true, color: GREEN }, paragraph: { spacing: { before: 280, after: 100 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [{ reference: "steps", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.RIGHT, style: { paragraph: { indent: { right: 500, hanging: 300 } } } }] }] },
  sections: [{
    properties: { page: { margin: { top: 1200, bottom: 1200, left: 1200, right: 1200 } } },
    children: [
      rtl([AR("ورشة زيانه", { bold: true, size: 56, color: GREEN })], { alignment: AlignmentType.CENTER, spacing: { after: 60 } }),
      rtl([AR("من الفكرة إلى الإعلان بالذكاء الاصطناعي", { size: 30, color: GOLD })], { alignment: AlignmentType.CENTER, spacing: { after: 120 } }),
      rtl([AR("برومبتات الورشة", { bold: true, size: 40, color: RED })], { alignment: AlignmentType.CENTER, spacing: { after: 360 } }),
      rtl([AR("كيف تستخدمين هذا الملف", { bold: true, size: 28, color: GREEN })]),
      ...[
        "كل برومبت له رقم (مثل V1 أو I3)، ونفس الرقم مكتوب على المربع المنقط في الشريحة.",
        "انسخي البرومبت (المربع الأخضر) وحطيه في الأداة المكتوبة، بنفس الإعدادات.",
        "في PowerPoint احذفي المربع المنقط، وحطي الفيديو أو الصورة مكانه من: إدراج ← فيديو / صورة / صوت.",
        "ابدئي بـ I3 (ورقة الشخصية)، وبعدين I4 إلى I7 مع إرفاق I3 كمرجع، وبعدها حرّكيها في V3 إلى V6.",
        "البرومبتات بالإنجليزي لأن النماذج تفهمها أدق، ونص التعليق الصوتي بالعربي.",
      ].map((t) => new Paragraph({ bidirectional: true, alignment: AlignmentType.RIGHT, numbering: { reference: "steps", level: 0 }, spacing: { after: 80 }, children: [AR(t)] })),
      rtl([AR("اليوم الأول · العين والصورة", { bold: true, size: 40, color: RED })], { heading: "Heading1", pageBreakBefore: true }),
      ...P.day1.flatMap(item),
      rtl([AR("اليوم الثاني · الحركة والصوت", { bold: true, size: 40, color: RED })], { heading: "Heading1", pageBreakBefore: true }),
      ...P.day2.flatMap(item),
    ],
  }],
});

Packer.toBuffer(doc).then((b) => { const f = path.join(__dirname, "..", "برومبتات-الورشة.docx"); fs.writeFileSync(f, b); console.log("ok", f); });
