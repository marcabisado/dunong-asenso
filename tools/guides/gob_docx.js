// Builds the Word (.docx) downloads for the letter templates and the business plan template.
// Run after gob_gen.py (which writes /tmp/gob_tpl.json):  node tools/guides/gob_docx.js .
const fs = require('fs'), path = require('path');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, BorderStyle,
        AlignmentType, LevelFormat, ShadingType } = require('docx');
const ROOT = process.argv[2] || '.';
const { LETTERS, BP } = JSON.parse(fs.readFileSync('/tmp/gob_tpl.json', 'utf8'));
const OUT = path.join(ROOT, 'guides', 'files');
fs.mkdirSync(OUT, { recursive: true });

const FONT = 'Arial';
const styles = {
  default: { document: { run: { font: FONT, size: 24 } } },
  paragraphStyles: [
    { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 30, bold: true }, paragraph: { spacing: { before: 0, after: 200 }, keepNext: true } },
    { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
      run: { font: FONT, size: 26, bold: true }, paragraph: { spacing: { before: 280, after: 120 }, keepNext: true } },
  ],
};
const numbering = { config: [{ reference: 'b', levels: [{ level: 0, format: LevelFormat.BULLET, text: '\u2022',
  alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] }] };
const page = { size: { width: 11906, height: 16838 }, margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } }; // A4, 1 inch
const footer = (en) => new Paragraph({ spacing: { before: 360 }, children: [new TextRun({ text: en
  ? 'Free template from Dunong Asenso (asenso.dunong.org). Replace everything in [brackets].'
  : 'Libreng template mula sa Dunong Asenso (asenso.dunong.org). Palitan ang lahat ng nasa [bracket].', size: 18, italics: true, color: '666666' })] });

function letterDoc(L, en) {
  const kids = [];
  for (const p of L.p) {
    if (p === '[sig]') {
      kids.push(new Paragraph({ spacing: { before: 600, after: 0 }, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: '000000', space: 1 } },
        indent: { right: 5200 }, children: [new TextRun('')] }));
    } else if (p.startsWith('- ')) {
      kids.push(new Paragraph({ numbering: { reference: 'b', level: 0 }, spacing: { after: 80 }, children: [new TextRun(p.slice(2))] }));
    } else if (p.startsWith('## ')) {
      kids.push(new Paragraph({ spacing: { before: 240, after: 80 }, children: [new TextRun({ text: p.slice(3), bold: true })] }));
    } else {
      const bold = /^(Paksa|Subject):/.test(p) || /^(KGG\.|HON\.)/.test(p);
      kids.push(new Paragraph({ spacing: { after: 160 }, children: [new TextRun({ text: p, bold })] }));
    }
  }
  kids.push(footer(en));
  return new Document({ styles, numbering, sections: [{ properties: { page }, children: kids }] });
}

function bpDoc(en) {
  const i = en ? 1 : 0, W = 9026, c1 = 3400, c2 = W - c1;
  const border = { style: BorderStyle.SINGLE, size: 4, color: '999999' };
  const borders = { top: border, bottom: border, left: border, right: border };
  const kids = [new Paragraph({ style: 'Heading1', children: [new TextRun(en ? 'Simple business plan' : 'Simpleng business plan')] }),
    new Paragraph({ spacing: { after: 160 }, children: [new TextRun(en ? 'For a loan application to SB Corp, P3, an LGU, DOST or OWWA. Fill in each line.' : 'Para sa aplikasyon ng loan sa SB Corp, P3, LGU, DOST o OWWA. Punan ang bawat linya.')] })];
  for (const sec of BP) {
    kids.push(new Paragraph({ style: 'Heading2', children: [new TextRun(sec[i])] }));
    kids.push(new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [c1, c2], rows: sec[2].map(f => new TableRow({ children: [
      new TableCell({ borders, width: { size: c1, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: 'F2F2F2', color: 'auto' },
        margins: { top: 100, bottom: 100, left: 120, right: 120 }, children: [new Paragraph({ children: [new TextRun({ text: f[i], bold: true })] })] }),
      new TableCell({ borders, width: { size: c2, type: WidthType.DXA }, margins: { top: 100, bottom: 100, left: 120, right: 120 },
        children: [new Paragraph({ children: [new TextRun('')] }), new Paragraph({ children: [new TextRun('')] })] }),
    ] })) }));
  }
  kids.push(footer(en));
  return new Document({ styles, numbering, sections: [{ properties: { page }, children: kids }] });
}

(async () => {
  const jobs = [];
  for (const k of Object.keys(LETTERS)) for (const lang of ['tl', 'en']) {
    const L = LETTERS[k][lang]; jobs.push([L.file, letterDoc(L, lang === 'en')]);
  }
  jobs.push(['Simpleng-Business-Plan-Template', bpDoc(false)], ['Simple-Business-Plan-Template', bpDoc(true)]);
  for (const [name, doc] of jobs) {
    const f = path.join(OUT, name + '.docx');
    fs.writeFileSync(f, await Packer.toBuffer(doc)); console.log(f);
  }
})();
