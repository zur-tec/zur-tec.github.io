// דוח ללקוח: דפי A4 על בלאנק של צור, הלוגו שקוף על כל הדף, ואריזה ל-PDF.
const REP = { w: 794, h: 1123, k: 2, m: 56, top: 158, bottom: 1052 };
async function reportPages(D, logoSrc) {
  const logo = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('הלוגו לא נטען. נסו שוב.')); i.src = logoSrc; }), F = "'Noto Sans Hebrew',Heebo,Arial,sans-serif";
  await Promise.all([300, 400, 500].map(w => document.fonts.load(`${w} 16px 'Noto Sans Hebrew'`, 'אבג').catch(() => {})));
  const { w, h, k, m } = REP, R = w - m, W = w - 2 * m, pages = []; let c, y;
  const font = (s, b = 300) => c.font = `${b} ${s}px ${F}`;
  const text = (t, x, yy, s, o = {}) => { font(s, o.b); c.fillStyle = o.c || '#1B1C1F'; c.textAlign = o.a || 'right'; c.fillText(t, x, yy, o.max); };
  const wrap = (t, s, b, mw) => { font(s, b); const L = []; let l = ''; for (const x of String(t).split(/\s+/)) { const n = l ? l + ' ' + x : x; if (c.measureText(n).width > mw && l) { L.push(l); l = x; } else l = n; } if (l) L.push(l); return L; };
  const line = (yy, col = '#DDD8CE', x1 = m, x2 = R) => { c.strokeStyle = col; c.lineWidth = 1; c.beginPath(); c.moveTo(x1, yy); c.lineTo(x2, yy); c.stroke(); };
  const page = () => { const v = Object.assign(document.createElement('canvas'), { width: w * k, height: h * k }); c = v.getContext('2d'); c.scale(k, k); c.direction = 'rtl'; c.textBaseline = 'alphabetic'; c.fillStyle = '#fff'; c.fillRect(0, 0, w, h); pages.push(v);
    text('בס"ד', R, 28, 11, { c: '#6B6D75' }); c.drawImage(logo, R - 218, 38, 218, 218 * logo.height / logo.width); text(D.date, m, 62, 13, { a: 'left', c: '#6B6D75' }); line(134, '#C8A269'); y = REP.top; };
  const room = n => { if (y + n > REP.bottom) page(); };
  const para = (t, s = 14, o = {}) => { for (const l of wrap(t, s, o.b, o.w || W)) { room(s * 1.55); text(l, R, y + s, s, o); y += s * 1.55; } y += o.after ?? 8; };
  const head = (t, need = 90) => { room(need); y += 16; text(t, R, y + 20, 21, { c: '#111214' }); y += 34; };
  page();
  text('הערכה ראשונית למערכת החשמל', R, y + 26, 30, { c: '#111214' }); y += 44; if (D.name) para(`לכבוד ${D.name.replace(/[,\s]+$/, '')},`, 17, { b: 400, after: 2 }); if (D.who) para(D.who, 13, { c: '#6B6D75', after: 4 }); para(D.intro, 14, { c: '#4B4D54', after: 14 });
  // מספרים
  const bw = (W - 12 * (D.kpi.length - 1)) / D.kpi.length; D.kpi.forEach(([a, b], i) => { const x = R - i * (bw + 12) - bw; c.fillStyle = '#F7F4EE'; c.beginPath(); c.roundRect(x, y, bw, 78, 10); c.fill(); text(a, x + bw - 12, y + 26, 12.5, { c: '#6B6D75', max: bw - 24 }); text(b, x + bw - 12, y + 57, 21, { b: 400, max: bw - 24 }); }); y += 98;
  para(D.say, 15, { after: 6 });
  head('מה כלול'); for (const t of D.lines) { room(28); text(t, R, y + 15, 14); y += 23; line(y); y += 5; } para(D.incl, 12.5, { c: '#6B6D75', after: 4 });
  if (D.bars) { head(D.bars.title, 230); const H = 130, b = D.bars.v, mx = Math.max(D.bars.lim, ...b) * 1.08, s = W / b.length, Y = v => y + H - v / mx * H; b.forEach((v, i) => { c.beginPath(); c.rect(R - (i + 1) * s + s * .18, Y(v), s * .64, y + H - Y(v)); if (v > D.bars.lim) { c.strokeStyle = '#8A8C93'; c.lineWidth = 1; c.stroke(); } else { c.fillStyle = '#C5C6CA'; c.fill(); } }); c.strokeStyle = '#8A6236'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(m, Y(D.bars.lim)); c.lineTo(R, Y(D.bars.lim)); c.stroke(); line(y + H, '#8A8C93'); y += H + 10; para(D.bars.note, 12.5, { c: '#6B6D75', after: 4 }); }
  head('הנתונים שהוזנו', 130); for (const [a, b] of D.inputs) { const L = wrap(b, 14, 300, W - 190); room(L.length * 21 + 8); text(a, R, y + 15, 14, { c: '#6B6D75' }); L.forEach((l, i) => text(l, R - 180, y + 15 + i * 21, 14)); y += L.length * 21 + 3; line(y); y += 5; }
  head('כל האפשרויות', 230); const X = [0, 118, 212, 312, 402, 520, 606].map(v => R - v), row = (a, o) => { room(30); a.forEach((t, i) => text(t, X[i], y + 15, 12.5, { ...o, max: (X[i] - (X[i + 1] ?? m)) - 8 })); y += 23; line(y); y += 5; };
  row(['מטרה', 'סוללה', 'ממיר', 'סולארי', 'עלות', 'חיסכון בשנה', 'החזר'], { c: '#6B6D75' }); D.table.forEach(r => row(r.cells, r.on ? { b: 500 } : {})); y += 4;
  head('תעריף לפי שעות, תעו"ז'); para(D.tou);
  head('לפני שסוגרים'); for (const [a, b] of D.checks) { room(20 + wrap(b, 13.5, 300, W).length * 21); para(a, 14, { b: 500, after: 0 }); para(b, 13.5, { c: '#4B4D54', after: 9 }); }
  room(58); y += 2; line(y); y += 8; para(D.legal, 12.5, { c: '#4B4D54' });
  // סימן המים מעל התוכן, ותחתית
  const g = logo.width / 2576, mark = document.createElement('canvas'); mark.width = 1000; mark.height = 1420; const q = mark.getContext('2d'); q.drawImage(logo, 1795 * g, 35 * g, 745 * g, 795 * g, 60, 0, 880, 939); q.drawImage(logo, 636 * g, 88 * g, 800 * g, 390 * g, 170, 1020, 660, 322); q.globalCompositeOperation = 'source-in'; q.fillStyle = '#8A6236'; q.fillRect(0, 0, 1000, 1420);
  pages.forEach((p, i) => { c = p.getContext('2d'); c.globalAlpha = .075; c.drawImage(mark, 97, 160, 600, 852); c.globalAlpha = 1;
    c.fillStyle = '#111214'; c.beginPath(); c.roundRect(m, 1062, W, 32, 16); c.fill(); text('צור מערכות חשמל מתקדמות בע"מ', R - 18, 1083, 13, { c: '#E6C992', b: 400 }); c.direction = 'ltr'; text('02-6447181   ·   zur-tec.com   ·   office@zur-tec.com', m + 18, 1083, 12.5, { c: '#F2F2F0', a: 'left' }); c.direction = 'rtl'; text(`עמוד ${i + 1} מתוך ${pages.length}`, w / 2, 1111, 10.5, { a: 'center', c: '#6B6D75' }); });
  return pages;
}
// PDF מינימלי: תמונת JPEG אחת לכל דף
async function pagesToPdf(pages) {
  const T = new TextEncoder(), parts = [], off = []; let n = 0; const add = b => { if (typeof b === 'string') b = T.encode(b); parts.push(b); n += b.length; }, obj = (i, ...b) => { off[i] = n; add(`${i} 0 obj\n`); b.forEach(add); add('\nendobj\n'); };
  add('%PDF-1.4\n'); obj(1, '<</Type/Catalog/Pages 2 0 R>>'); obj(2, `<</Type/Pages/Count ${pages.length}/Kids[${pages.map((_, i) => `${3 + i * 3} 0 R`).join(' ')}]>>`);
  for (let i = 0; i < pages.length; i++) { const p = pages[i], a = 3 + i * 3, j = new Uint8Array(await (await new Promise(r => p.toBlob(r, 'image/jpeg', .86))).arrayBuffer()), s = 'q 595.28 0 0 841.89 0 0 cm /I Do Q';
    obj(a, `<</Type/Page/Parent 2 0 R/MediaBox[0 0 595.28 841.89]/Resources<</XObject<</I ${a + 1} 0 R>>>>/Contents ${a + 2} 0 R>>`); obj(a + 1, `<</Type/XObject/Subtype/Image/Width ${p.width}/Height ${p.height}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${j.length}>>\nstream\n`, j, '\nendstream'); obj(a + 2, `<</Length ${s.length}>>\nstream\n${s}\nendstream`); }
  const x = n, N = off.length; add(`xref\n0 ${N}\n0000000000 65535 f \n` + off.slice(1).map(o => String(o).padStart(10, '0') + ' 00000 n \n').join('') + `trailer\n<</Size ${N}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF`);
  return new Blob(parts, { type: 'application/pdf' });
}
