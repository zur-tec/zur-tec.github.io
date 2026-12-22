// מנוע המחשבון המוסדי – צור מערכות. תעריפים באגורות לפני מע"מ. כל התוצאות בשקלים כולל מע"מ.
const CFG = {
  vat: 18,
  tariff: { // תעו"ז מתח נמוך, רשות החשמל, בתוקף מ-1.1.2027
    winter:     { months: [12, 1, 2],        from: 17, to: 22, allDays: true,  peak: 98.54,  off: 40.33 },
    transition: { months: [3, 4, 5, 10, 11], from: 17, to: 22, allDays: false, peak: 43.02,  off: 39.56 },
    summer:     { months: [6, 7, 8, 9],      from: 17, to: 23, allDays: false, peak: 147.43, off: 43.70 }
  },
  flat: 54.78, touFixed: 20.56, meter: 249.29, must: { kwh: 40000, amps: 200 }, // אחיד מ-1.1.2027; תוספת קבועה לחודש בתעו"ז; התקנת מונה חכם; ספי החובה
  feedIn: [[15, 48], [100, 37.3], [300, 24.5], [630, 18.9]], feedCut: 8,
  mod: { kwh: 15.3, price: 6900, install: 650, installMin: 6000, maxBatt: 40, inv: [[10, 6950], [15, 9900], [20, 11600]] },
  // קבינטים, כולל מע"מ, בלי הובלה, הנפה והתקנה. kwh: הסוללה בלבד, בלי ממיר. fixed: ממיר מובנה, [קוט"ש, קילוואט, מחיר הממיר]. flex: ממיר לבחירה, [קוט"ש, קילוואט מרבי מהסוללה, כמה קבינטים לכל ממיר]
  cab: { kwh: 1100, inv: [[50, 27260], [80, 34690], [110, 42000]], fixed: [[100, 50, 27260], [261, 125, 46000]], flex: [[128, 86, 2], [161, 107, 2]] },
  solar: { perKwp: 3000, m2PerKwp: 7, maxKwp: 630, month: [93, 99, 136, 155, 173, 178, 181, 172, 151, 127, 100, 91] },
  reserve: 15, usable: 90, eff: 90, peakMargin: 20,
  fade: 2, om: 1, esc: 1.5, disc: 6, years: 15,
  genCost: 2.5, rangeLow: 5, rangeHigh: 15
};
const PROFILES = {
  yeshiva: { name: 'ישיבה / פנימייה', sat: .7, fri: .85, m: [10,9,8,7,7,9,9,8,9,8,8,10], h: [4,3,3,3,3,4,6,8,8,7,7,7,8,8,7,7,7,8,9,10,10,9,7,5] },
  school:  { name: 'בית ספר / תלמוד תורה', sat: .3, fri: .6, m: [10,10,9,7,9,10,6,4,9,8,9,9], h: [2,2,2,2,2,2,4,8,10,10,10,10,10,9,8,6,4,3,3,2,2,2,2,2] },
  shul:    { name: 'בית כנסת / בית מדרש', sat: 1.4, fri: 1, m: [9,9,8,7,7,9,10,10,10,8,7,6], h: [2,2,2,2,2,4,7,8,8,7,6,6,6,6,6,6,7,8,9,10,9,7,5,3] },
  hotel:   { name: 'מלון / אולם / מתחם נופש', sat: 1.1, fri: 1.1, m: [7,7,7,8,8,10,12,12,9,8,6,6], h: [5,5,4,4,4,5,7,8,8,7,7,7,7,7,7,7,8,9,10,10,10,9,7,6] },
  office:  { name: 'משרדים / מסחר', sat: .3, fri: .55, m: [8,7,7,7,8,10,11,11,10,8,7,8], h: [3,3,3,3,3,3,4,6,9,10,10,10,10,10,10,10,9,7,5,4,4,3,3,3] },
  factory: { name: 'מפעל / תעשייה', sat: .25, fri: .4, m: [8,8,8,8,8,9,9,9,9,8,8,8], h: [2,2,2,2,2,3,6,10,10,10,10,10,9,10,10,9,5,3,2,2,2,2,2,2] },
  home:    { name: 'בית פרטי גדול / בניין', sat: 1.05, fri: 1.05, m: [10,9,7,6,7,9,11,11,9,7,6,8], h: [4,3,3,3,3,4,6,7,6,5,5,5,5,5,5,6,7,9,10,10,10,9,7,5] }
};
const sum = a => a.reduce((x, y) => x + y, 0);
const iso = d => d.toISOString().slice(0, 10);
const addDay = (s, n) => iso(new Date(Date.parse(s + 'T00:00Z') + n * 864e5));
const dow = s => new Date(s + 'T00:00Z').getUTCDay();

// ---------- לוח עברי: שבתות וימים טובים בארץ ----------
const HEB = new Intl.DateTimeFormat('en-u-ca-hebrew', { day: 'numeric', month: 'long', timeZone: 'UTC' });
const _hc = {};
function yomTov(s) {
  if (s in _hc) return _hc[s];
  const p = HEB.formatToParts(new Date(s + 'T12:00Z')), d = +p.find(x => x.type === 'day').value, m = p.find(x => x.type === 'month').value;
  let n = '';
  if (m === 'Tishri') n = d < 3 ? 'ראש השנה' : d === 10 ? 'יום כיפור' : d === 15 ? 'סוכות' : d === 22 ? 'שמחת תורה' : '';
  if (m === 'Nisan') n = d === 15 ? 'פסח' : d === 21 ? 'שביעי של פסח' : '';
  if (m === 'Sivan' && d === 6) n = 'שבועות';
  return _hc[s] = n;
}
const holy = s => dow(s) === 6 || !!yomTov(s);
const dayType = s => holy(s) ? 'sat' : (dow(s) === 5 || holy(addDay(s, 1))) ? 'fri' : 'wk';

// שקיעה בירושלים בשעון ישראל (שעות עשרוניות)
const TZ = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Jerusalem', hour: '2-digit', hour12: false });
function sunset(s) {
  const t = Date.parse(s + 'T12:00Z'), off = (+TZ.format(t)) - 12;
  const n = (t - Date.parse(s.slice(0, 4) + '-01-01T12:00Z')) / 864e5, g = 2 * Math.PI / 365 * n;
  const eq = 229.18 * (.000075 + .001868 * Math.cos(g) - .032077 * Math.sin(g) - .014615 * Math.cos(2 * g) - .040849 * Math.sin(2 * g));
  const de = .006918 - .399912 * Math.cos(g) + .070257 * Math.sin(g) - .006758 * Math.cos(2 * g) + .000907 * Math.sin(2 * g);
  const la = 31.78 * Math.PI / 180, ha = Math.acos(Math.cos(90.833 * Math.PI / 180) / (Math.cos(la) * Math.cos(de)) - Math.tan(la) * Math.tan(de)) * 180 / Math.PI;
  return { set: (720 - 4 * (35.22 - ha) - eq) / 60 + off, len: ha / 7.5 };
}
// כניסת שבת 40 דקות לפני השקיעה, יציאה 40 דקות אחריה (באינדקס רבע שעה)
const inQ = s => Math.floor((sunset(s).set - 40 / 60) * 4);
const outQ = s => Math.min(96, Math.ceil((sunset(s).set + 40 / 60) * 4));

// ייצור סולארי לרבע שעה, לקילוואט מותקן (PVGIS ירושלים, גג שטוח)
function pvQ(s) {
  const m = +s.slice(5, 7) - 1, u = sunset(s), rise = u.set - u.len, o = new Array(96).fill(0);
  for (let q = 0; q < 96; q++) { const t = (q + .5) / 4; if (t > rise && t < u.set) o[q] = Math.sin(Math.PI * (t - rise) / u.len) ** 1.3; }
  const day = CFG.solar.month[m] / new Date(Date.UTC(+s.slice(0, 4), m + 1, 0)).getUTCDate(), k = day / sum(o);
  return o.map(v => v * k);
}

// ---------- קריאת דוח רבע שעתי ----------
function parseIec(rows) {
  const c = v => (v == null ? '' : String(v)).trim(); let hi = -1; const col = {}, info = {};
  for (let i = 0; i < Math.min(rows.length, 200); i++) {
    const r = rows[i] || [];
    if (c(r[0]) === 'שם לקוח') for (let k = 1; k < 4; k++) if (c((rows[i + k] || [])[0])) { info.name = c(rows[i + k][0]); break; }
    if (Array.from(r).some(x => c(x).includes('תחילת הפעימה'))) {
      hi = i; Array.from(r).forEach((x, j) => { const t = c(x);
        if (t.includes('מספר מונה')) col.meter = j; else if (t.startsWith('תאריך')) col.date = j;
        else if (t.includes('תחילת הפעימה')) col.time = j; else if (t.includes('צריכה')) col.kwh = j; else if (t.includes('הזרמה')) col.inj = j; });
      break;
    }
  }
  if (hi < 0 || col.date == null || col.kwh == null) throw new Error('לא מצאנו בקובץ טבלת צריכה רבע שעתית. צריך את קובץ "נתוני צריכה" ממונה חכם של חברת החשמל.');
  const day = v => { if (typeof v === 'number') return iso(new Date(Math.round((Math.floor(v) - 25569) * 864e5)));
    let m = c(v).match(/^(\d{1,2})[\/.\-](\d{1,2})[\/.\-](\d{2,4})/); if (m) return `${m[3].length === 2 ? '20' + m[3] : m[3]}-${m[2].padStart(2, 0)}-${m[1].padStart(2, 0)}`;
    m = c(v).match(/^\d{4}-\d{2}-\d{2}/); return m && m[0]; };
  const qtr = v => { if (typeof v === 'number') return Math.floor((v % 1) * 96 + 1e-4); const m = c(v).match(/(\d{1,2}):(\d{2})/); return m ? +m[1] * 4 + Math.floor(+m[2] / 15) : null; };
  const M = {}; let inj = 0;
  for (let i = hi + 1; i < rows.length; i++) { const r = rows[i]; if (!r) continue;
    const d = day(r[col.date]), q = qtr(r[col.time]), k = parseFloat(r[col.kwh]); if (!d || q == null || isNaN(k)) continue;
    const id = col.meter == null ? 'מונה' : c(r[col.meter]) || 'מונה', D = ((M[id] ??= {})[d] ??= { q: new Array(96).fill(0), n: 0 });
    D.q[q] += k; D.n++; if (col.inj != null) inj += parseFloat(r[col.inj]) || 0; }
  const ids = Object.keys(M); if (!ids.length) throw new Error('הקובץ נפתח, אבל לא נמצאו בו נתוני צריכה.');
  let dup = false, use = ids;
  if (ids.length === 2) { let a = 0, x = 0; const [A, B] = ids.map(i => M[i]);
    for (const d in A) if (B[d]) for (let q = 0; q < 96; q++) { a += A[d].q[q]; x += Math.abs(A[d].q[q] - B[d].q[q]); }
    dup = a > 0 && x / a < .05; if (dup) use = [Object.keys(A).length >= Object.keys(B).length ? ids[0] : ids[1]]; }
  const all = {};
  for (const id of use) for (const d in M[id]) { const A = all[d] ??= { q: new Array(96).fill(0), full: true }; M[id][d].q.forEach((v, q) => A.q[q] += v); if (M[id][d].n < 92) A.full = false; }
  const days = Object.keys(all).sort().filter(d => all[d].full).map(d => ({ d, q: all[d].q }));
  if (days.length < 7) throw new Error('בקובץ יש פחות משבוע של ימים מלאים. צריך לפחות שבוע, ועדיף שנה.');
  return { name: info.name, days, dup, meters: ids.length, inj };
}
// בלי דוח: שנה משוערת לפי צריכה שנתית וסוג המקום
function estimateDays(annual, prof, year = 2027) {
  const P = PROFILES[prof], hs = sum(P.h), mt = sum(P.m), days = []; let d = year + '-01-01';
  while (d.startsWith(year)) { days.push({ d, w: P[dayType(d)] ?? 1, m: +d.slice(5, 7) - 1 }); d = addDay(d, 1); }
  const mw = Array(12).fill(0); days.forEach(x => mw[x.m] += x.w);
  return days.map(x => { const k = annual * P.m[x.m] / mt * x.w / mw[x.m]; return { d: x.d, q: Array.from({ length: 96 }, (_, q) => k * P.h[q >> 2] / hs / 4) }; });
}

// מי שעובד היום עם גנרטור בשבת: המונה לא רואה את השבת, ולכן מפזרים את הצריכה שהוזנה על שעות השבת
function fillShabbat(days, kwh, prof) {
  const P = PROFILES[prof].h;
  return days.map(x => { const a = holy(x.d), nx = holy(addDay(x.d, 1)); if (!a && !nx) return x;
    const i = a ? 0 : inQ(x.d), o = a && !nx ? outQ(x.d) : 96, k = kwh / 100 / (sum(P) / 24);
    return { d: x.d, q: x.q.map((v, q) => q >= i && q < o ? P[q >> 2] * k : v) }; });
}
// ---------- ניתוח הצריכה ----------
function profileLoad(days, prof) {
  const map = Object.fromEntries(days.map(x => [x.d, x.q])), blocks = [];
  let peak = { kw: 0 }; days.forEach(x => x.q.forEach((v, q) => { if (v * 4 > peak.kw) peak = { kw: v * 4, d: x.d, q }; }));
  for (const { d } of days) {
    if (!holy(d) || holy(addDay(d, -1))) continue;
    const ds = [addDay(d, -1), d]; while (holy(addDay(ds.at(-1), 1))) ds.push(addDay(ds.at(-1), 1));
    if (ds.some(x => !map[x])) continue;
    const load = [], pv = [];
    ds.forEach((x, i) => { const a = i ? 0 : inQ(x), b = i === ds.length - 1 ? outQ(x) : 96; load.push(...map[x].slice(a, b)); pv.push(...pvQ(x).slice(a, b)); });
    blocks.push({ d, days: ds.length - 1, name: ds.slice(1).map(yomTov).find(Boolean) || '', kwh: sum(load), kw: Math.max(...load) * 4, h: load.length / 4, load, pv });
  }
  const eve = days.filter(x => dayType(x.d) === 'wk').map(x => sum(x.q.slice(68, 92)));
  // שנה מייצגת: כל יום ב-2027 מקבל יום מדוד מאותו חודש וסוג; חודש חסר נלקח מהקרוב ומתוקן עונתית
  const pool = {}; for (const x of days) ((pool[+x.d.slice(5, 7) - 1] ??= {})[dayType(x.d)] ??= []).push(x.q);
  const have = Object.keys(pool).map(Number), cur = {}, year = []; const W = PROFILES[prof].m, dist = (a, b) => Math.min(Math.abs(a - b), 12 - Math.abs(a - b));
  for (let d = '2027-01-01'; d < '2028'; d = addDay(d, 1)) {
    const m = +d.slice(5, 7) - 1, t = dayType(d); let s = m, k = 1;
    if (!pool[m]) { s = have.reduce((b, x) => dist(x, m) < dist(b, m) ? x : b); k = W[m] / W[s]; }
    const L = pool[s][t] || pool[s].wk || Object.values(pool[s])[0], i = cur[s + t] = (cur[s + t] ?? -1) + 1;
    year.push({ d, t, m, q: L[i % L.length].map(v => v * k) });
  }
  return { days, blocks, single: blocks.filter(b => b.days === 1), long: blocks.filter(b => b.days > 1), peak, eve, year, missing: 12 - have.length, annual: sum(year.map(x => sum(x.q))) };
}
const pct = (a, p) => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.min(s.length - 1, Math.ceil(p * s.length) - 1)] : 0; };
const cover = (a, c) => c === 'all' ? Math.max(0, ...a) : c === 'avg' ? (a.length ? sum(a) / a.length : 0) : pct(a, .9);
// הסוללה הדרושה בשבת אחת כשיש סולארי: הגירעון המצטבר הגדול ביותר
function deficit(b, kwp) { let d = 0, m = 0; for (let i = 0; i < b.load.length; i++) { d = Math.max(0, d + b.load[i] - b.pv[i] * kwp); m = Math.max(m, d); } return m; }

// ---------- ציוד ומחיר ----------
function modular(kwh, kw) {
  const M = CFG.mod, n = Math.max(1, Math.ceil(kwh / M.kwh - .02)); let best = null;
  for (const [p, pr] of M.inv) { const k = Math.max(1, Math.ceil(kw / p - .02)); if (k > 6) continue; const c = k * pr; if (!best || c < best.c) best = { k, p, c }; }
  if (!best) return null;
  const inst = Math.max(M.installMin, n * M.install);
  return { type: 'mod', kwh: n * M.kwh, kw: best.k * best.p, n, inv: best, cost: n * M.price + best.c + inst, over: n > M.maxBatt,
    lines: [[`${n} מצברי ליתיום ${M.kwh} קוט"ש`, n * M.price], [`${best.k > 1 ? best.k + ' ממירים היברידיים' : 'ממיר היברידי'} ${best.p} קילוואט`, best.c], ['הובלה, הנפה והתקנה', inst]] };
}
function cabinet(kwh, kw, ci) { // ci: 'auto' או כמות x הספק, למשל '2x80'
  const C = CFG.cab, own = /^(\d)x(\d+)$/.exec(ci || ''), name = (n, e) => `${n > 1 ? n + ' קבינטים' : 'קבינט'} ${e} קוט"ש`, ship = ['הובלה, הנפה והתקנה: לא כלולות במחיר', null]; let b = null;
  const add = x => { x.w = x.cost * (1 + .02 * x.n); if (!b || x.w < b.w) b = x; }; // מעט יחידות עדיף
  if (!own) for (const [e, p, pr] of C.fixed) { const n = Math.max(1, Math.ceil(kwh / e - .02), Math.ceil(kw / p - .02)), a = n * e * C.kwh, c = n * pr; add({ n, e, p, k: n, fix: true, kwh: n * e, kw: n * p, pw: n * p, cost: a + c, lines: [[name(n, e), a], [`${n > 1 ? n + ' ממירים מובנים' : 'ממיר מובנה'} ${p} קילוואט`, c], ship] }); }
  for (const [e, lim, per] of C.flex) { const n0 = Math.max(1, Math.ceil(kwh / e - .02), own ? 1 : Math.ceil(kw / lim - .02));
    for (const [p, pr] of C.inv) for (let n = n0; n < n0 + 3; n++) for (let k = Math.ceil(n / Math.max(1, per)); k <= Math.max(2, n); k++) {
      const pw = Math.min(k * p, n * lim); if (own ? k !== +own[1] || p !== +own[2] : pw < kw * .98) continue;
      const a = n * e * C.kwh, c = k * pr; add({ n, e, p, k, kwh: n * e, kw: k * p, pw, low: pw < kw * .98, cost: a + c, lines: [[name(n, e), a], [k > 1 ? `${k} ממירים היברידיים ${p} קילוואט` : `ממיר היברידי ${p} קילוואט`, c], ship] }); } }
  if (!b && own) return { ...cabinet(kwh, kw, 'auto'), noFit: true }; // הממיר שנבחר לא מספיק למספר הקבינטים הדרוש
  return { type: 'cab', ...b };
}
function pick(kwh, kw, equip, ci) { const m = modular(kwh, kw), c = cabinet(kwh, kw, ci); return equip === 'cab' ? c : equip === 'mod' ? m || c : m && !m.over ? m : c; }

// ---------- הדמיית שנה (לפי שעה) ----------
const season = m => { for (const k in CFG.tariff) if (CFG.tariff[k].months.includes(m + 1)) return CFG.tariff[k]; };
const feedRate = kw => { let p = 0, s = 0; for (const [c, a] of CFG.feedIn) { if (kw <= p) break; s += (Math.min(kw, c) - p) * a; p = c; } return kw ? s / kw * (1 - CFG.feedCut / 100) : 0; };
function hourly(L) { return L.hours ??= L.year.map(x => { const h = f => Array.from({ length: 24 }, (_, i) => sum(f.slice(i * 4, i * 4 + 4))); const S = season(x.m);
  const sh = Array(24).fill(false), a = holy(x.d), nx = holy(addDay(x.d, 1)); for (let i = 0; i < 24; i++) sh[i] = a ? nx || i * 4 < outQ(x.d) : nx && i * 4 + 2 >= inQ(x.d);
  return { l: h(x.q), pv: h(pvQ(x.d)), sh, S, pk: i => (S.allDays || x.t === 'wk') && i >= S.from && i < S.to }; }); }
function simulate(L, o) { // o: {kwh, kw, kwp, shab, gen, flat}
  const H = hourly(L), v = 1 + CFG.vat / 100, e = Math.sqrt(CFG.eff / 100), C = (o.kwh || 0) * CFG.usable / 100, P = o.kw || 0, fr = feedRate(o.kwp || 0) / 100; let soc = C, cost = 0, exp = 0, dis = 0, shGrid = 0, shAll = 0;
  H.forEach((D, di) => {
    const N = H[di + 1], shabNext = D.sh.some(Boolean) || N?.sh[0];
    for (let h = 0; h < 24; h++) {
      const s = D.sh[h], pk = !o.flat && D.pk(h), pr = (o.flat ? CFG.flat : pk ? D.S.peak : D.S.off) / 100 * v; let n = D.l[h] - D.pv[h] * (o.kwp || 0), room = P, g = 0;
      if (s) shAll += D.l[h];
      if (n < 0) { const c = Math.min(-n, P, (C - soc) / e); soc += c * e; exp += -n - c; room -= c; n = 0; }
      const use = C && (s ? o.shab : pk && D.S.peak * CFG.eff / 100 > D.S.off && !(o.shab && shabNext && !D.S.allDays));
      if (use) { const x = Math.min(n, P, soc * e); soc -= x / e; dis += x; n -= x; }
      if (s && o.shab) shGrid += n;
      if (s && o.gen) cost += n * CFG.genCost; else g = n;
      if (C && !use && !s && !pk) { const c = Math.min(room, (C - soc) / e); soc += c * e; g += c; }
      cost += g * pr;
    }
  });
  return { cost: cost - exp * fr, exp, dis, shGrid, shAll };
}
const fixedTou = () => CFG.touFixed * 12 * (1 + CFG.vat / 100);
const mustTou = (L, amps) => L.annual > CFG.must.kwh || amps >= CFG.must.amps;
// השוואת תעריף אחיד לתעו"ז על אותה צריכה. shift = איזה חלק מצריכת השעות היקרות עובר לשעות הזולות באותו יום
function compareTariffs(L, shift = 0, gen = false) {
  const v = (1 + CFG.vat / 100) / 100, out = { winter: null, transition: null, summer: null }; for (const k in out) out[k] = { kwh: 0, peak: 0, flat: 0, tou: 0 };
  for (const D of hourly(L)) { const k = Object.keys(CFG.tariff).find(x => CFG.tariff[x] === D.S), o = out[k];
    for (let h = 0; h < 24; h++) { if (gen && D.sh[h]) continue; const e = D.l[h], p = D.pk(h) ? e * (1 - shift) : 0; o.kwh += e; o.peak += p; o.flat += e * CFG.flat * v; o.tou += (p * D.S.peak + (e - p) * D.S.off) * v; } }
  const T = f => sum(Object.values(out).map(x => x[f])), fixed = fixedTou();
  return { seasons: out, kwh: T('kwh'), peak: T('peak'), flat: T('flat'), tou: T('tou') + fixed, fixed, save: T('flat') - T('tou') - fixed };
}
function money(capB, capS, save) {
  let cum = -(capB + capS), npv = cum, pay = null; const om = capB * CFG.om / 100, T = capB + capS;
  for (let y = 1; y <= 25; y++) { const s = save * (1 + CFG.esc / 100) ** (y - 1) * (1 - (capB / T * CFG.fade + capS / T * .5) / 100) ** (y - 1) - om; const b = cum; cum += s; if (pay == null && cum >= 0 && s > 0) pay = y - 1 - b / s; if (y <= CFG.years) npv += s / (1 + CFG.disc / 100) ** y; }
  return { pay, npv };
}

// ---------- המלצה ----------
const GOALS = { shabbat: 'חשמל לשבת', save: 'חיסכון מרבי', arb: 'ארביטראז\'', solar: 'סולארי', store: 'אגירה', combo: 'משולב' };
function recommend(L, inp, goal) { // inp: {roof, amps, cover, equip, gen, shabKwh}
  const conn = Math.sqrt(3) * 400 * inp.amps / 1000, m = 1 + CFG.reserve / 100, pm = 1 + CFG.peakMargin / 100, kwpMax = Math.floor(Math.min(inp.roof / CFG.solar.m2PerKwp, conn, CFG.solar.maxKwp));
  const base = L['b' + !!inp.gen + !!inp.flat] ??= simulate(L, { gen: inp.gen, flat: inp.flat }).cost;
  const make = (kwh, kw, kwp, shab) => {
    const eq = kwh > 0 ? pick(kwh, kw, inp.equip, inp.ci) : null, so = { kwh: eq?.kwh, kw: Math.min(eq?.pw ?? eq?.kw ?? 0, conn), kwp, shab, gen: inp.gen }; let r = simulate(L, so), tar = 'tou';
    if (inp.flat) { r.cost += fixedTou(); const f = simulate(L, { ...so, flat: true }); if (f.cost < r.cost) { r = f; tar = 'flat'; } } // מי שבתעריף אחיד: בוחרים את התעריף הזול יותר עם המערכת
    const capS = kwp * CFG.solar.perKwp, save = base - r.cost; return { goal, tar, eq, kwp, needKwh: kwh, needKw: kw, capB: eq?.cost || 0, capS, cost: (eq?.cost || 0) + capS, save, r, base, conn, kwpMax, shab, ...money(eq?.cost || 0, capS, save) };
  };
  const B = L.single.length ? L.single : L.blocks, ks = L.kwScale || 1, sk = ks * cover(B.map(b => b.kw), inp.cover === 'avg' ? 'most' : inp.cover) * pm, eve = pct(L.eve, .9);
  const better = (a, b) => !b || (a.npv > 0 || b.npv > 0 ? a.npv > b.npv : (a.pay ?? 99) < (b.pay ?? 99)) ? a : b;
  const sweep = kwps => { let best; const seen = {}; for (const kwp of kwps) for (let f = 0; f <= 1.3; f += .1) { const k = eve * f; if (!k && !kwp) continue; const q = k ? pick(k, k / 4, inp.equip, inp.ci) : null, id = kwp + '|' + q?.kwh + '|' + q?.kw; if (seen[id]) continue; seen[id] = 1; best = better(make(q?.kwh || 0, k / 4, kwp, false), best); } return best; };
  if (goal === 'shabbat') return B.length ? make(cover(B.map(b => b.kwh), inp.cover) * m, sk, 0, true) : null;
  if (goal === 'combo') return kwpMax >= 3 && B.length ? make(Math.max(1, cover(B.map(b => deficit(b, kwpMax)), inp.cover) * m), sk, kwpMax, true) : null;
  if (goal === 'solar') return kwpMax >= 3 ? make(0, 0, kwpMax, false) : null;
  if (goal === 'arb') return sweep([0]);
  if (goal === 'save') return sweep(kwpMax >= 3 ? [0, kwpMax] : [0]);
  if (goal === 'store') return make(eve * m, L.peak.kw * ks * 1.1, 0, false);
}
if (typeof module !== 'undefined') module.exports = { compareTariffs, mustTou, fillShabbat, CFG, PROFILES, GOALS, parseIec, estimateDays, profileLoad, recommend, cover, deficit, yomTov, sunset, inQ, outQ, simulate, feedRate, modular, cabinet };
