// Render the block descriptions from tools/export_docx_data.py into Word files in downloads/word/.
// Usage: node tools/make_docx.js docs.json
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, BorderStyle,
  AlignmentType, LevelFormat, Footer, PageNumber, TabStopType, ShadingType, HeightRule, PageBreak,
} = require("docx");

const OUT = path.join(__dirname, "..", "downloads", "word");
fs.mkdirSync(OUT, { recursive: true });
const docs = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));

const INK = "1F2A30", SOFT = "4A5A63", RULE = "8A969C";
const BODY = "Georgia", HEAD = "Arial";
const TEXTW = 10080; // 8.5in - 2 x 0.75in, in DXA
const IN = 1440;

const R = (runs, extra = {}) => runs.map(r => new TextRun({ text: r.text, bold: r.b || extra.bold, italics: r.i || extra.italics, size: extra.size, font: extra.font, color: extra.color }));

function para(b, inCell = false) {
  const st = b.style;
  const base = { spacing: { after: inCell ? 60 : 120 } };
  if (st === "kicker") return new Paragraph({ ...base, children: R(b.runs, { font: HEAD, size: 20, bold: true, color: SOFT }) });
  if (st === "question") return new Paragraph({ ...base, spacing: { after: 160 }, children: R(b.runs, { italics: true, size: 28 }) });
  if (st === "small") return new Paragraph({ ...base, children: R(b.runs, { size: 18, color: SOFT }) });
  if (st === "clue") return new Paragraph({ spacing: { after: 50 }, children: R(b.runs, { size: 19 }) });
  if (st === "card") return new Paragraph({ ...base, children: R(b.runs, { size: 22 }) });
  if (st === "note") return new Paragraph({ ...base, border: { top: dashed(), bottom: dashed(), left: dashed(), right: dashed() }, children: R(b.runs, { font: HEAD, size: 18 }) });
  return new Paragraph({ ...base, children: R(b.runs) });
}
const dashed = () => ({ style: BorderStyle.DASHED, size: 6, color: INK, space: 4 });
const line = () => ({ style: BorderStyle.SINGLE, size: 4, color: RULE, space: 1 });

function lines(n, h, width = TEXTW) {
  // A borderless table whose rows have only a bottom rule: Word merges the borders of
  // consecutive bordered paragraphs, so paragraphs can't be used for writing lines.
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const rows = [];
  for (let i = 0; i < n; i++) rows.push(new TableRow({ height: { value: Math.round(h * IN), rule: HeightRule.EXACT }, children: [new TableCell({ width: { size: width, type: WidthType.DXA }, borders: { top: none, left: none, right: none, bottom: line() }, children: [new Paragraph("")] })] }));
  return [new Table({ width: { size: width, type: WidthType.DXA }, columnWidths: [width], borders: { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none }, rows }), new Paragraph({ spacing: { before: 0, after: 0, line: 120, lineRule: "exact" }, children: [] })];
}

function image(b, inCell = false) {
  const ext = path.extname(b.path).slice(1).toLowerCase().replace("jpeg", "jpg");
  const out = [new Paragraph({ spacing: { after: b.caption ? 40 : 100 }, children: [new ImageRun({ type: ext === "jpg" ? "jpg" : ext, data: fs.readFileSync(b.path), transformation: { width: Math.round(b.w * 96), height: Math.round(b.h * 96) }, altText: { title: "Image", description: "Image", name: "Image" } })] })];
  if (b.caption) out.push(new Paragraph({ spacing: { after: 140 }, children: R(b.caption, { size: 16, color: SOFT, font: HEAD }) }));
  return out;
}

function cellChildren(blocks) {
  let out = [];
  for (const b of blocks) out = out.concat(render(b, true));
  return out.length ? out : [new Paragraph("")];
}

function table(b) {
  const widths = b.widths.map(p => Math.round(TEXTW * p / 100));
  widths[widths.length - 1] += TEXTW - widths.reduce((a, c) => a + c, 0);
  const sz = b.small ? 18 : 20;
  const border = { style: BorderStyle.SINGLE, size: 6, color: INK };
  const borders = { top: border, bottom: border, left: border, right: border };
  const cell = (runs, w, head) => new TableCell({
    width: { size: w, type: WidthType.DXA }, borders,
    shading: head ? { type: ShadingType.CLEAR, fill: "EEF1F0", color: "auto" } : undefined,
    margins: { top: b.tight ? 30 : 60, bottom: b.tight ? 30 : 60, left: 90, right: 90 },
    children: [new Paragraph({ children: R(runs, { size: sz, font: head ? HEAD : undefined, bold: head }) })],
  });
  const rows = [new TableRow({ tableHeader: true, children: b.head.map((h, i) => cell(h, widths[i], true)) })];
  for (const r of b.rows) rows.push(new TableRow({ height: b.minh ? { value: Math.round(b.minh * IN), rule: HeightRule.ATLEAST } : undefined, children: r.map((c, i) => cell(c, widths[i], false)) }));
  return [new Table({ width: { size: TEXTW, type: WidthType.DXA }, columnWidths: widths, rows }), new Paragraph({ spacing: { after: 120 }, children: [] })];
}

function grid(b) {
  const w = Math.floor(TEXTW / b.cols);
  const widths = Array(b.cols).fill(w); widths[b.cols - 1] += TEXTW - w * b.cols;
  const bd = b.dashed ? { style: BorderStyle.DASHED, size: 6, color: INK } : { style: BorderStyle.SINGLE, size: 8, color: INK };
  const borders = { top: bd, bottom: bd, left: bd, right: bd };
  const rows = [];
  for (let i = 0; i < b.cells.length; i += b.cols) {
    const cells = [];
    for (let j = 0; j < b.cols; j++) {
      const content = b.cells[i + j];
      render.cellW = widths[j];
      cells.push(new TableCell({ width: { size: widths[j], type: WidthType.DXA }, borders, margins: { top: 90, bottom: 60, left: 110, right: 110 }, children: content ? cellChildren(content) : [new Paragraph("")] }));
    }
    rows.push(new TableRow({ cantSplit: b.cols > 2, height: b.minh ? { value: Math.round(b.minh * IN), rule: HeightRule.ATLEAST } : undefined, children: cells }));
  }
  return [new Table({ width: { size: TEXTW, type: WidthType.DXA }, columnWidths: widths, rows }), new Paragraph({ spacing: { after: 120 }, children: [] })];
}

function takeBreak() { const v = !!render.pending; render.pending = false; return v; }

function render(b, inCell = false) {
  switch (b.t) {
    case "h1": return [new Paragraph({ heading: "Heading1", pageBreakBefore: takeBreak(), children: R(b.runs) })];
    case "h2": return [new Paragraph({ heading: "Heading2", pageBreakBefore: takeBreak(), children: R(b.runs) })];
    case "h3": return [new Paragraph({ heading: "Heading3", children: R(b.runs) })];
    case "p": { const brk = takeBreak(); const p = para(b, inCell); return brk ? [new Paragraph({ pageBreakBefore: true, spacing: { after: 0 }, children: [] }), p] : [p]; }
    case "lines": return lines(b.n, b.h, inCell ? render.cellW - 240 : TEXTW);
    case "bullets": return b.items.map(it => new Paragraph({ numbering: { reference: "bullets", level: 0 }, spacing: { after: 80 }, children: R(it) }));
    case "numbers": { render.n = (render.n || 0) + 1; const ref = "numbers" + render.n; return b.items.map(it => new Paragraph({ numbering: { reference: ref, level: 0 }, spacing: { after: 80 }, children: R(it) })); }
    case "break": render.pending = true; return [];
    case "nameline": return [new Paragraph({ spacing: { after: 200 }, border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: INK, space: 4 } }, children: [new TextRun({ text: `${b.name || "Name"}: ________________________________     ${b.date || "Date"}: ______________`, font: HEAD, size: 20 })] })];
    case "image": return image(b, inCell);
    case "table": return table(b);
    case "grid": return grid(b);
    case "box": { const bw = inCell ? render.cellW - 240 : TEXTW; const label = b.label ? [new Paragraph({ children: R(b.label, { size: 17, color: SOFT, font: HEAD }) })] : [new Paragraph("")];
      return [new Table({ width: { size: bw, type: WidthType.DXA }, columnWidths: [bw], rows: [new TableRow({ height: { value: Math.round(b.h * IN), rule: HeightRule.EXACT }, children: [new TableCell({ width: { size: bw, type: WidthType.DXA }, borders: { top: line(), bottom: line(), left: line(), right: line() }, margins: { top: 60, left: 100 }, children: label })] })] }), new Paragraph({ spacing: { after: 60 }, children: [] })]; }
    case "cut": return [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 200, after: 200 }, border: { bottom: dashed() }, children: [new TextRun({ text: "cut here", size: 14, color: SOFT, font: HEAD })] })];
    default: throw new Error("unknown block " + b.t);
  }
}

(async () => {
  for (const d of docs) {
    render.n = 0;
    const children = [];
    for (const b of d.blocks) children.push(...render(b));
    const numberingConfigs = [{ reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }];
    for (let i = 1; i <= 12; i++) numberingConfigs.push({ reference: "numbers" + i, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] });
    const doc = new Document({
      title: d.title, creator: "Teaching the Historical Sciences",
      styles: {
        default: { document: { run: { font: BODY, size: 22, color: INK, language: { value: d.lang === "es" ? "es-MX" : "en-US" } } } },
        paragraphStyles: [
          { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: HEAD, size: 40, bold: true, color: INK }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true, outlineLevel: 0 } },
          { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: HEAD, size: 27, bold: true, color: INK }, paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, outlineLevel: 1 } },
          { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: HEAD, size: 23, bold: true, color: INK }, paragraph: { spacing: { before: 120, after: 60 }, keepNext: true, outlineLevel: 2 } },
        ],
      },
      numbering: { config: numberingConfigs },
      sections: [{
        properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1080, bottom: 1080, left: 1080, right: 1080 } } },
        footers: { default: new Footer({ children: [new Paragraph({
          tabStops: [{ type: TabStopType.RIGHT, position: TEXTW }],
          children: [new TextRun({ text: d.foot || "Teaching the Historical Sciences · teachingthehistoricalsciences.com · Free to copy and adapt for noncommercial use (CC BY-NC 4.0)", size: 15, color: SOFT, font: HEAD }),
                     new TextRun({ children: ["\t", PageNumber.CURRENT], size: 18, color: SOFT, font: HEAD })] })] }) },
        children,
      }],
    });
    fs.writeFileSync(path.join(OUT, d.file), await Packer.toBuffer(doc));
    console.log("wrote", d.file);
  }
})();
