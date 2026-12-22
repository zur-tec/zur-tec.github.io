// קריאת חשבונות חשמל מ-PDF, בדפדפן בלבד.
const num = t => parseFloat(String(t).replace(/,/g, ''));
// lines: שורות טקסט מימין לשמאל. מחזיר { from, to, amps, mult, tariff, demand, fix, rows: [{kind, from, to, kwh, ok}] }
function parseBill(lines) {
  const all = lines.join('\n'), P = lines.map(l => /תקופה/.test(l) && l.match(/(\d\d)\/(\d\d)\/(\d{4}).*?(\d\d)\/(\d\d)\/(\d{4})/)).find(Boolean) || all.match(/(\d\d)\/(\d\d)\/(\d{4})[^\d]{1,12}(\d\d)\/(\d\d)\/(\d{4})/);
  if (!P) return null;
  const [from, to] = [`${P[3]}-${P[2]}-${P[1]}`, `${P[6]}-${P[5]}-${P[4]}`].sort(), rows = []; let kind = '', mult = 1;
  const date = (d, m) => { for (let y = +to.slice(0, 4); y >= +from.slice(0, 4) - 1; y--) { const s = `${y}-${m}-${d}`; if (s <= addDay(to, 3)) return s; } };
  for (const l of lines) {
    const g = l.match(/הכפלה\s*:?\s*(\d+)/); if (g && !/הפרשי/.test(l)) mult = +g[1];
    const r = l.match(/(\d\d)\/(\d\d)[ |]+(\d\d)\/(\d\d)[ |]+(\d{1,3})[ |]+([\d,]+)[ |]+([\d,]+)[ |]+([\d,]+)[ |]+([\d.]+)[ |]+([\d,.]+)/);
    const k = l.match(/פסגה|גבע|שפל|כללי|ביתי|אחיד/); if (k && r) kind = k[0] === 'פסגה' ? 'peak' : /גבע|שפל/.test(k[0]) ? 'off' : 'flat';
    if (!r) continue;
    const end = date(r[1], r[2]), kwh = num(r[8]), days = +r[5];
    rows.push({ kind: kind || 'flat', from: addDay(end, 1 - days), to: end, kwh, ok: Math.abs((num(r[6]) - num(r[7])) * mult - kwh) <= mult + 1 });
  }
  const dem = [...all.matchAll(/ש\.ב\.?[ |]*(?:פסגה|גבע|שפל)[ |]+([\d,.]+)[ |]+\d\d\/\d{4}/g)].map(m => num(m[1])).filter(v => v > 0), A = all.match(/3\s*[Xx×]\s*(\d{2,4})/);
  const T = all.match(/בגין צריכה[^\n]*?סה"כ[ |]*([\d,]+)[ |]*קוט/), sumR = rows.reduce((a, r) => a + r.kwh, 0), off = T && Math.abs(num(T[1]) - sumR) > Math.max(5, num(T[1]) * .01);
  return { from, to, amps: A ? +A[1] : 0, mult, off: !!off, hv: /מ"ג-(פסגה|שפל)/.test(all), tariff: /תעו"?ז/.test(all) && rows.some(r => r.kind !== 'flat') ? 'tou' : 'flat', demand: dem.length ? Math.max(...dem) : 0, fix: /תיקון צריכה/.test(all), rows };
}
// איחוד השורות לתקופות: פסגה ושפל לכל תקופה
function toPeriods(b) {
  const o = {}; for (const r of b.rows) { const p = o[r.from + r.to] ??= { from: r.from, to: r.to, peak: 0, off: 0, tou: r.kind !== 'flat' }; if (r.kind === 'peak') p.peak += r.kwh; else p.off += r.kwh; }
  return Object.values(o).filter(p => p.peak + p.off > 0);
}
// מחשבונות לימים: צורת היום לפי סוג המקום, והסכומים בדיוק לפי החשבון
function billsToDays(periods, prof, gen) {
  const P = PROFILES[prof], out = {};
  for (const b of periods) {
    const ds = []; for (let d = b.from; d <= b.to && ds.length < 400; d = addDay(d, 1)) ds.push(d);
    const D = ds.map(d => { const t = dayType(d), S = season(+d.slice(5, 7) - 1), w = P[t] ?? 1, a = holy(d), nx = holy(addDay(d, 1)), i = a ? 0 : nx ? inQ(d) : 96, o = a && !nx ? outQ(d) : 96;
      return { d, pk: q => (S.allDays || t === 'wk') && q >= S.from * 4 && q < S.to * 4, q: Array.from({ length: 96 }, (_, q) => gen && q >= i && q < o ? 0 : w * P.h[q >> 2]) }; });
    let sp = 0, so = 0; for (const x of D) x.q.forEach((v, q) => x.pk(q) ? sp += v : so += v);
    const split = b.tou && b.peak > 0, kp = split ? (sp ? b.peak / sp : 0) : (b.peak + b.off) / (sp + so), ko = split ? b.off / so : kp;
    for (const x of D) out[x.d] = x.q.map((v, q) => v * (x.pk(q) ? kp : ko));
  }
  return Object.keys(out).sort().map(d => ({ d, q: out[d] }));
}

// ---------- קבצים ----------
let _pdf; const script = u => new Promise((ok, no) => { const s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = () => no(new Error('רכיב קריאת ה-PDF לא נטען. בדקו את החיבור לאינטרנט, או הזינו ידנית.')); document.head.append(s); });
const loadPdf = () => _pdf ??= (async () => { const b = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/'; await script(b + 'pdf.min.js'); await script(b + 'pdf.worker.min.js'); return window.pdfjsLib; })().catch(e => { _pdf = null; throw e; });
const jpeg = c => new Promise(r => c.toBlob(r, 'image/jpeg', .88));
async function pdfLines(doc) {
  const out = []; for (let n = 1; n <= doc.numPages; n++) { const R = []; for (const i of (await (await doc.getPage(n)).getTextContent()).items) { if (!i.str.trim()) continue; const x = i.transform[4], y = i.transform[5], r = R.find(r => Math.abs(r.y - y) < 3); if (r) r.t.push([x, i.str]); else R.push({ y, t: [[x, i.str]] }); }
    out.push(...R.sort((a, b) => b.y - a.y).map(r => r.t.sort((a, b) => b[0] - a[0]).map(t => t[1].trim()).join(' | '))); }
  return out;
}
async function scanned() { throw new Error('את החשבון הזה אי אפשר לקרוא לבד, כי הוא סרוק או מצולם. הורידו PDF מאתר חברת החשמל, או הזינו את המספרים ידנית.'); }
async function readBill(file) {
  if (/pdf$/i.test(file.type) || /\.pdf$/i.test(file.name)) {
    const lib = await loadPdf(), doc = await lib.getDocument({ data: new Uint8Array(await file.arrayBuffer()), verbosity: 0 }).promise, b = parseBill(await pdfLines(doc));
    if (b?.rows.length) return b;
    const im = []; for (let n = 1; n <= Math.min(4, doc.numPages); n++) { const p = await doc.getPage(n), v = p.getViewport({ scale: 1600 / p.getViewport({ scale: 1 }).height }), c = Object.assign(document.createElement('canvas'), { width: v.width, height: v.height }); await p.render({ canvasContext: c.getContext('2d'), viewport: v }).promise; im.push(await jpeg(c)); }
    return scanned(im);
  }
  if (!/^image\//.test(file.type)) throw new Error('אפשר להעלות PDF או תמונה.');
  const bm = await createImageBitmap(file), k = Math.min(1, 1900 / Math.max(bm.width, bm.height)), c = Object.assign(document.createElement('canvas'), { width: bm.width * k, height: bm.height * k }); c.getContext('2d').drawImage(bm, 0, 0, c.width, c.height);
  return scanned([await jpeg(c)]);
}
if (typeof module !== 'undefined') module.exports = { parseBill, toPeriods, billsToDays };
