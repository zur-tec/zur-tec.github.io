// קריאת קובץ אקסל או CSV בדפדפן בלבד, בלי לשלוח אותו לשום מקום
async function readXlsxRows(buf) {
  const u8 = new Uint8Array(buf), dv = new DataView(buf);
  let eocd = -1;
  for (let i = u8.length - 22; i >= Math.max(0, u8.length - 70000); i--) if (dv.getUint32(i, true) === 0x06054b50) { eocd = i; break; }
  if (eocd < 0) throw new Error('הקובץ אינו קובץ Excel תקין');
  const n = dv.getUint16(eocd + 10, true); let p = dv.getUint32(eocd + 16, true);
  const files = {};
  for (let k = 0; k < n; k++) {
    const method = dv.getUint16(p + 10, true), csize = dv.getUint32(p + 20, true);
    const nl = dv.getUint16(p + 28, true), el = dv.getUint16(p + 30, true), cl = dv.getUint16(p + 32, true), lo = dv.getUint32(p + 42, true);
    const name = new TextDecoder().decode(u8.subarray(p + 46, p + 46 + nl));
    files[name] = { method, csize, lo };
    p += 46 + nl + el + cl;
  }
  const get = async name => {
    const f = files[name]; if (!f) return null;
    const lnl = dv.getUint16(f.lo + 26, true), lel = dv.getUint16(f.lo + 28, true);
    const data = u8.subarray(f.lo + 30 + lnl + lel, f.lo + 30 + lnl + lel + f.csize);
    if (f.method === 0) return new TextDecoder().decode(data);
    const ds = new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
    return await new Response(ds).text();
  };
  const xml = t => new DOMParser().parseFromString(t, 'application/xml');
  const ss = [];
  const sst = await get('xl/sharedStrings.xml');
  if (sst) for (const si of xml(sst).getElementsByTagName('si')) ss.push(Array.from(si.getElementsByTagName('t')).map(t => t.textContent).join(''));
  const colIdx = ref => { let c = 0; for (const ch of ref) { if (ch >= 'A' && ch <= 'Z') c = c * 26 + ch.charCodeAt(0) - 64; else break; } return c - 1; };
  const sheets = Object.keys(files).filter(f => /^xl\/worksheets\/sheet\d+\.xml$/.test(f)).sort();
  for (const sh of sheets) {
    const doc = xml(await get(sh));
    const rows = [];
    for (const row of doc.getElementsByTagName('row')) {
      const r = [];
      for (const c of row.getElementsByTagName('c')) {
        const t = c.getAttribute('t'), v = c.getElementsByTagName('v')[0];
        let val = null;
        if (t === 's' && v) val = ss[+v.textContent];
        else if (t === 'inlineStr') val = Array.from(c.getElementsByTagName('t')).map(x => x.textContent).join('');
        else if (t === 'str' && v) val = v.textContent;
        else if (v) val = +v.textContent;
        r[colIdx(c.getAttribute('r') || 'A')] = val;
      }
      rows[(+row.getAttribute('r') || rows.length + 1) - 1] = r;
    }
    if (rows.some(r => r && r.some(c => typeof c === 'string' && c.includes('תחילת הפעימה')))) return rows;
  }
  throw new Error('לא נמצא בקובץ גיליון עם נתוני פעימות');
}
function csvRows(text) { return text.replace(/^﻿/, '').split(/\r?\n/).map(l => l.split(/,(?=(?:[^"]*"[^"]*")*[^"]*$)/).map(c => c.replace(/^"|"$/g, '').trim())); }
