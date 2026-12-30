// The data of the diagrams in How MC+LNN Works, from the Utah Sample Data and the app's own code. Writes method-data.json for method.py.
// From this folder, with the aquiferx repo beside this one:
//   ../../../aquiferx/node_modules/.bin/esbuild method-data.ts --bundle --platform=node --format=esm --outfile=raw/method-data.mjs
//   node raw/method-data.mjs
// The well is (B- 4- 2) 8dcc- 1 in the East Shore Area: not read from 1961 to 1984, with a neighbor 26 km away that follows it (FAR)
// and a well 1.4 km away that doesn't (NEAR). The six rounds are drawn on EVEN, a well in Escalante Valley read once or twice a
// year, and the hidden readings on CHECKED, (C-23- 2)30bcc- 1 in Central Sevier Valley, read once a year.
import * as fs from 'fs';
import { EigenvalueDecomposition, Matrix } from '../../../aquiferx/node_modules/ml-matrix';
import { planImputation, basinOf, fillTask } from '../../../aquiferx/services/imputationPipeline';
import { rankNeighbours, softImpute, N_ANCHORS, N_UNITS, N_XFIT, RHOS } from '../../../aquiferx/services/mclnn/core';
import { Pcg64 } from '../../../aquiferx/services/mclnn/rng';
import { interpolatePCHIP } from '../../../aquiferx/utils/interpolation';
import { checkWindow } from '../../../aquiferx/utils/imputationSeries';

const DIR = '../../../aquiferx/public/data/utah', AQUIFER = '3';
const WELL = '410523112053301', FAR = '411835111593001', NEAR = '410520112043101', EVEN = '374344113322403', CHECKED = '384635112040801';

const csv = (file: string) => {
  const [head, ...rows] = fs.readFileSync(`${DIR}/${file}`, 'utf8').trim().split(/\r?\n/);
  const names = head.split(',');
  return rows.map(r => {
    const cells = (r.match(/("([^"]|"")*"|[^,]*)(,|$)/g) ?? []).map(c => c.replace(/,$/, '').replace(/^"|"$/g, ''));
    return Object.fromEntries(names.map((n, i) => [n, cells[i]])) as Record<string, string>;
  });
};
const wells = csv('wells.csv'), here = wells.filter(w => w.aquifer_id === AQUIFER);
const all = csv('data_wte.csv').filter(r => r.value !== '').map(r => {
  const [m, d, y] = r.date.split('/');
  return { wellId: r.well_id, aquifer: r.aquifer_id, date: `${y}-${m.padStart(2, '0')}-${d.padStart(2, '0')}`, value: +r.value, dataType: 'wte' };
});
const readings = all.filter(r => r.aquifer === AQUIFER);
const plan = planImputation({ title: 'x', minObservations: 5, minTimeSpan: 5, holdYears: 10, check: true },
  here.map(w => ({ id: w.well_id, name: w.well_name, aquiferId: AQUIFER })) as any, readings as any);
const basin = basinOf(plan), T = basin.T;

// The matrix wells in row order: the wells with readings in at least 10 months
const months = new Map<string, Set<string>>();
for (const r of readings) { if (!months.has(r.wellId)) months.set(r.wellId, new Set()); months.get(r.wellId)!.add(r.date.slice(0, 7)); }
const ids = here.map(w => w.well_id).filter(id => (months.get(id)?.size ?? 0) >= 10);
if (ids.length !== plan.raw.length) throw new Error('matrix rows do not match');
const i = ids.indexOf(WELL), series = plan.raw[i];
const ok = Uint8Array.from(basin.ok); ok[i] = 0;
const nb = rankNeighbours(series, plan.raw, ok, i);

// The table of step 2, as fillTarget makes it: the neighbors and the most complete wells, before and after matrix completion
const rows = [...new Set([...nb, ...basin.order.filter(a => a !== i && ok[a]).slice(0, N_ANCHORS)])], n = rows.length;
const X = new Float64Array(T * n);
rows.forEach((r, c) => { for (let t = 0; t < T; t++) X[t * n + c] = basin.Z[r][t]; });
const C = softImpute(X, T, n);
const r3 = (v: number) => Number.isNaN(v) ? null : +v.toFixed(3);
const column = (M: Float64Array, c: number) => Array.from({ length: T }, (_, t) => r3(M[t * n + c]));
const yearly = (M: Float64Array, c: number) => Array.from({ length: Math.floor(T / 12) }, (_, y) => {   // null under 6 months with a level
  const v = column(M, c).slice(12 * y, 12 * y + 12).filter(x => x !== null) as number[];
  return v.length < 6 ? null : r3(v.reduce((a, b) => a + b, 0) / v.length);
});
const sign = (j: number) => {   // of the correlation with the well
  const p = [...series.keys()].filter(t => !Number.isNaN(series[t]) && !Number.isNaN(plan.raw[j][t])), mean = (v: Float64Array) => p.reduce((a, t) => a + v[t], 0) / p.length;
  const a = mean(series), b = mean(plan.raw[j]);
  return Math.sign(p.reduce((q, t) => q + (series[t] - a) * (plan.raw[j][t] - b), 0));
};

// The forward reservoirs of step 3, drawn and run as in core.ts: one unit of each memory
const UNIT = { 0.5: 50, 0.9: 0, 0.99: 0 } as Record<number, number>;
const d = 3 + nb.length, N = N_UNITS;
const input = (t: number) => [basin.season[2 * t], basin.season[2 * t + 1], basin.trend[t], ...nb.map((_, q) => C[t * n + q])];
const states = RHOS.map(rho => {
  const g = Pcg64.forReservoir('basin_mf', 0, rho), s = 1 / Math.sqrt(N), draw = (k: number, f: () => number) => Array.from({ length: k }, f);
  const Win = draw(N * d, () => g.uniform(-0.5, 0.5)), W = draw(N * N, () => g.normal(0, 1));
  const e = new EigenvalueDecomposition(new Matrix(Array.from({ length: N }, (_, a) => W.slice(a * N, a * N + N))));
  const radius = Math.max(...e.realEigenvalues.map((v, k) => Math.hypot(v, e.imaginaryEigenvalues[k])));
  const b = draw(N, () => g.uniform(-0.2, 0.2));
  draw(2 * N * N, () => g.normal(0, s));
  const A = draw(N * N, () => g.normal(0, s)), c = draw(N, () => Math.log(rho / (1 - rho)) + 0.5 * g.uniform(-1, 1));
  let h = new Array(N).fill(0);
  const out: number[][] = [];
  for (let t = 0; t < T; t++) {
    const u = input(t);
    const z = b.map((v, a) => Math.tanh(v + u.reduce((q, x, j) => q + Win[a * d + j] * x, 0) + h.reduce((q, x, j) => q + (W[a * N + j] * rho / radius) * x, 0)));
    h = h.map((v, a) => { const gate = 1 / (1 + Math.exp(-(c[a] + z.reduce((q, x, j) => q + A[a * N + j] * x, 0)))); return gate * v + (1 - gate) * z[a]; });
    out.push(h);
  }
  return out.map(o => r3(o[UNIT[rho]]));
});

const fill = fillTask(basin, { id: 'fill', row: i, hidden: [] })!;
const own = (id: string) => all.filter(r => r.wellId === id).map(r => [r.date, r.value] as [string, number]).sort((a, b) => a[0] < b[0] ? -1 : 1);
const well = (id: string) => { const w = wells.find(x => x.well_id === id)!; return { name: w.well_name.trim(), lng: +w.long, lat: +w.lat, readings: own(id) }; };
const pos = (id: string) => { const w = here.find(x => x.well_id === id)!; return [+w.long, +w.lat]; };

// The first test on the evenly read well: six blocks of its months with readings
const even = (() => {
  const w = well(EVEN), k = w.readings.length, base = Math.floor(k / N_XFIT), extra = k % N_XFIT;
  const block: number[] = []; for (let b = 0; b < N_XFIT; b++) for (let q = 0; q < base + (b < extra ? 1 : 0); q++) block.push(b);
  return { ...w, block };
})();

// The hidden readings of a well: the app's check, with the estimate and the PCHIP curve of the years it hides
const checked = (() => {
  const A = '12', w = well(CHECKED), day = (ts: number) => new Date(ts).toISOString().slice(0, 10);
  const p = planImputation({ title: 'x', minObservations: 5, minTimeSpan: 5, holdYears: 10, check: true },
    wells.filter(q => q.aquifer_id === A).map(q => ({ id: q.well_id, name: q.well_name, aquiferId: A })) as any, all.filter(r => r.aquifer === A) as any);
  const f = fillTask(basinOf(p), p.tasks.find(t => t.id === `${CHECKED}|check`)!)!;
  const { from, to } = checkWindow(w.readings.map(r => Date.parse(r[0])));
  const hid = (r: [string, number]) => Date.parse(r[0]) > from && Date.parse(r[0]) < to, kept = w.readings.filter(r => !hid(r)), hidden = w.readings.filter(hid);
  const last = Date.parse(kept.filter(r => Date.parse(r[0]) <= from).pop()![0]), next = Date.parse(kept.find(r => Date.parse(r[0]) >= to)![0]);
  const pchip = (ts: number[]) => interpolatePCHIP(kept.map(r => Date.parse(r[0])), kept.map(r => r[1]), ts);
  const inGap = p.monthTs.map((ts, k) => [ts, k]).filter(([ts]) => ts > last && ts < next), at = (d: string) => f.inside[p.months.findIndex(m => m.slice(0, 7) === d.slice(0, 7))];
  const rmse = (e: number[]) => +Math.sqrt(e.reduce((q, x) => q + x * x, 0) / e.length).toFixed(2), curve = pchip(hidden.map(r => Date.parse(r[0])));
  return { name: w.name, kept, hidden, estimate: inGap.map(([ts, k]) => [day(ts), +f.inside[k].toFixed(2)]), pchip: pchip(inGap.map(([ts]) => ts)).map((v, k) => [day(inGap[k][0]), +v.toFixed(2)]),
    rmse: { estimate: rmse(hidden.map(r => at(r[0]) - r[1])), pchip: rmse(hidden.map((r, k) => curve[k] - r[1])) } };
})();

fs.writeFileSync('method-data.json', JSON.stringify({
  months: plan.months.map(m => m.slice(0, 7)), well: well(WELL), far: well(FAR), near: well(NEAR), rankOfFar: nb.indexOf(ids.indexOf(FAR)) + 1,
  matrixWells: ids.map(pos), neighbors: nb.map(j => pos(ids[j])), tableWells: n,
  signs: nb.map(sign),
  before: nb.map((_, c) => yearly(X, c)), after: nb.map((_, c) => yearly(C, c)), inputs: [2, 3, 4].map(c => column(C, c)), states, estimate: Array.from(fill.inside, v => +v.toFixed(2)), even, checked,
}) + '\n');
console.log('hidden readings', checked.name, checked.hidden.length, checked.rmse);
console.log('neighbors', nb.length, 'table', n, 'months', T, 'far is neighbor', nb.indexOf(ids.indexOf(FAR)) + 1, 'near among them', nb.includes(ids.indexOf(NEAR)), 'opposite', nb.filter(j => sign(j) < 0).length);
