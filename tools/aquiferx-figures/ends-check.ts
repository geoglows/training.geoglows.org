// Fill wells of the Utah Sample Data with the first and last 10 years of their readings hidden, with the app's own code. Writes
// ends-check.json for imputation.py. From this folder, with the aquiferx repo beside this one:
//   ../../../aquiferx/node_modules/.bin/esbuild ends-check.ts --bundle --platform=node --format=esm --outfile=raw/ends-check.mjs
//   node raw/ends-check.mjs        (node raw/ends-check.mjs list: the typical errors at every well that can be tested)
import * as fs from 'fs';
import { planImputation, basinOf, fillTask } from '../../../aquiferx/services/imputationPipeline';

const DIR = '../../../aquiferx/public/data/utah', AQUIFER = '17', WELL = '374648113430901';

const csv = (file: string) => {
  const [head, ...rows] = fs.readFileSync(`${DIR}/${file}`, 'utf8').trim().split(/\r?\n/);
  const names = head.split(',');
  return rows.map(r => {
    const cells = (r.match(/("([^"]|"")*"|[^,]*)(,|$)/g) ?? []).map(c => c.replace(/,$/, '').replace(/^"|"$/g, ''));
    return Object.fromEntries(names.map((n, i) => [n, cells[i]])) as Record<string, string>;
  });
};
const wells = csv('wells.csv').filter(w => w.aquifer_id === AQUIFER).map(w => ({ id: w.well_id, name: w.well_name, aquiferId: AQUIFER }));
const readings = csv('data_wte.csv').filter(r => r.aquifer_id === AQUIFER && r.value !== '').map(r => {
  const [m, d, y] = r.date.split('/');
  return { wellId: r.well_id, date: `${y}-${m.padStart(2, '0')}-${d.padStart(2, '0')}`, value: +r.value, dataType: 'wte' };
});

const YEARS = 10, YEAR = 365.25 * 864e5;
const plan = planImputation({ title: 'check', minObservations: 5, minTimeSpan: 5, holdYears: YEARS, check: false }, wells as any, readings as any);
const basin = basinOf(plan);
const day = (ts: number) => new Date(ts).toISOString().slice(0, 10);
const monthOf = (ts: number) => plan.months.findIndex(m => m.slice(0, 7) === day(ts).slice(0, 7));
const rmse = (e: number[]) => +Math.sqrt(e.reduce((a, x) => a + x * x, 0) / e.length).toFixed(2);

function run(target: (typeof plan.targets)[number]) {
  const R = target.readings, a = R[0].ts + YEARS * YEAR, b = R[R.length - 1].ts - YEARS * YEAR;
  const kept = R.filter(r => r.ts >= a && r.ts <= b), before = R.filter(r => r.ts < a), after = R.filter(r => r.ts > b);
  const months = new Set(kept.map(r => monthOf(r.ts)));
  if (target.row < 0 || months.size < 60 || before.length < 5 || after.length < 5 || kept[kept.length - 1].ts - kept[0].ts < 5 * YEAR) return null;
  const hidden = [...new Set([...before, ...after].map(r => monthOf(r.ts)))].filter(m => !months.has(m));
  const fill = fillTask(basin, { id: '', row: target.row, hidden } as any);
  if (!fill?.outside) return null;
  const first = kept[0], last = kept[kept.length - 1];
  const est = (r: { ts: number; value: number }) => fill.outside![monthOf(r.ts)] - r.value;
  const errors = (side: typeof before, held: number) => ({ mclnn: rmse(side.map(est)), repeat: rmse(side.map(r => held - r.value)) });
  const curve = (from: number, to: number) => plan.monthTs.flatMap((ts, i) => ts >= from && ts <= to ? [[day(ts), +fill.outside![i].toFixed(2)]] : []);
  return {
    well: target.well.name, id: target.well.id, months: months.size,
    kept: kept.map(r => [day(r.ts), r.value]), hidden: [...before, ...after].map(r => [day(r.ts), r.value]),
    before: curve(R[0].ts, first.ts), after: curve(last.ts, R[R.length - 1].ts),
    rmse: { before: errors(before, first.value), after: errors(after, last.value) },
  };
}
if (process.argv[2] === 'list') {
  for (const t of plan.targets) { const r = run(t); if (r) console.log(r.id, r.well, r.kept[0][0], r.kept[r.kept.length - 1][0], r.months, 'hidden', r.hidden.length, JSON.stringify(r.rmse)); }
} else fs.writeFileSync('ends-check.json', JSON.stringify(run(plan.targets.find(t => t.well.id === WELL)!)) + '\n');
