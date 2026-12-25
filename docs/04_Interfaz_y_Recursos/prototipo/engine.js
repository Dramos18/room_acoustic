// Motor acústico del prototipo. Equivalente Python (implementación real):
// Modelo/calculoRT2.py (Sabine, Eyring, Tr MID), Modelo/criteriosRT.py (NTC/BB93)
// y Modelo/alcons2.py (Peutz, D-022). Base de materiales: D-023.
const BANDAS = [125, 250, 500, 1000, 2000, 4000];
const Q_VOZ = 2;
const NIVELES = [ // D-019, misma fuente que reportePDF.NIVELES_ALCONS
  { max: 1.4, n: 'Excelente', c: '#128840', r: '0 – 1,4 %' },
  { max: 4.8, n: 'Buena', c: '#21b859', r: '1,4 – 4,8 %' },
  { max: 11.4, n: 'Regular', c: '#edbf14', r: '4,8 – 11,4 %' },
  { max: 24.2, n: 'Pobre', c: '#ed7a14', r: '11,4 – 24,2 %' },
  { max: 46.5, n: 'Mala', c: '#d11c1c', r: '24,2 – 46,5 %' },
  { max: Infinity, n: 'Crítico', c: '#8c1212', r: 'más de 46,5 %' }
];
function nivelAlcons(p) { return NIVELES.find(x => p <= x.max); }
function limiteNTC(V) { return V <= 283 ? 0.6 : V <= 566 ? 0.7 : null; }
const LIM_BB93 = 0.8;
function makeEngine(MATS) {
  const byName = {};
  MATS.forEach(m => byName[m.n] = m);
  const coef = n => (byName[n] ? byName[n].a.map(x => Math.min(1, x)) : null);
  const esPuesto = n => byName[n] && byName[n].u === 'u' && /Pupitre|Butaca/.test(n);
  const PERSONA = 'Persona sentada (estudiante) con su silla';
  function areas(L, W, H) {
    return { Frontal: W * H, Trasera: W * H, Izquierda: L * H, Derecha: L * H, Piso: L * W, Techo: L * W };
  }
  // room: {L,W,H,s:{zona:{m,o:[{n,m,a}]}},x:[{n,m,c}],r}
  function calcular(room, ocup) {
    const { L, W, H } = room;
    const V = L * W * H, S = 2 * (L * W + L * H + W * H), base = areas(L, W, H);
    const A = [0, 0, 0, 0, 0, 0];
    const detalle = [];
    for (const z of Object.keys(base)) {
      const sup = room.s[z];
      const ad = (sup.o || []).reduce((t, o) => t + o.a, 0);
      const neta = base[z] - ad;
      const c = coef(sup.m);
      for (let k = 0; k < 6; k++) A[k] += neta * c[k];
      detalle.push({ z, m: sup.m, area: base[z], neta });
      for (const o of sup.o || []) {
        const co = coef(o.m);
        for (let k = 0; k < 6; k++) A[k] += o.a * co[k];
      }
    }
    let puestos = 0, silla = null;
    for (const o of room.x || []) {
      const co = coef(o.m);
      for (let k = 0; k < 6; k++) A[k] += o.c * co[k];
      if (esPuesto(o.m)) { puestos += o.c; silla = silla || o.m; }
    }
    const ocupados = Math.floor(puestos * ocup / 100);
    const Ao = A.slice();
    if (ocupados > 0) {
      const p = coef(PERSONA), sc = coef(silla);
      for (let k = 0; k < 6; k++) Ao[k] += ocupados * (p[k] - sc[k]);
    }
    const estado = Aa => {
      const sab = Aa.map(a => 0.161 * V / a);
      const eyr = Aa.map(a => -0.161 * V / (S * Math.log(1 - Math.min(a / S, 0.999))));
      const mid = arr => (arr[2] + arr[3] + arr[4]) / 3;
      const alfa = Aa[4] / S, R = S * alfa / (1 - alfa), Dc = 0.14 * Math.sqrt(Q_VOZ * R);
      const T = sab[4], r = room.r;
      const cerca = r <= 3.16 * Dc;
      const alcons = cerca ? 200 * r * r * T * T / (V * Q_VOZ) : 9 * T;
      return { A: Aa, sab, eyr, midS: mid(sab), midE: mid(eyr), alfa, R, Dc, alcons, cerca, nivel: nivelAlcons(alcons) };
    };
    const vacia = estado(A), media = estado(Ao);
    const lim = limiteNTC(V);
    const cumple = (e, l) => l == null ? null : (e.midS <= l && e.midE <= l);
    return {
      V, S, detalle, puestos, ocupados, ocup, vacia, media, limNTC: lim,
      ntc: cumple(media, lim), bb93: cumple(vacia, LIM_BB93)
    };
  }
  // Módulo 2: %ALCons independiente con D-022 (Dc = 0,14·√(Q·R), R = S·ᾱ/(1−ᾱ))
  function alconsDirecto({ r, T, V, alfa, S }) {
    const R = S * alfa / (1 - alfa), Dc = 0.14 * Math.sqrt(Q_VOZ * R), cerca = r <= 3.16 * Dc;
    const alcons = cerca ? 200 * r * r * T * T / (V * Q_VOZ) : 9 * T;
    return { R, Dc, cerca, alcons, nivel: nivelAlcons(alcons) };
  }
  return { calcular, alconsDirecto, coef, byName, esPuesto };
}
if (typeof module !== 'undefined') module.exports = { makeEngine, BANDAS, NIVELES, limiteNTC, nivelAlcons };
