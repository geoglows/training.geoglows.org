// Fill one well of the Utah Sample Data with the first and last 10 years of its readings hidden, with the app's own code. Writes
// ends-check.json for imputation.py. From this folder, with the aquiferx repo beside this one:
//   ../../../aquiferx/node_modules/.bin/esbuild ends-check.ts --bundle --platform=node --format=esm --outfile=raw/ends-check.mjs
//   node raw/ends-check.mjs
import * as fs from 'fs';
import { planImputation, basinOf, fillTask, assembleModel } from '../../../aquiferx/services/imputationPipeline';

const DIR = '../../../aquiferx/public/data/utah', AQUIFER = '17', WELL = '374753113464601';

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
const own = readings.filter(r => r.wellId === WELL).map(r => ({ ...r, ts: Date.parse(r.date) })).sort((a, b) => a.ts - b.ts);
const a = own[0].ts + YEARS * YEAR, b = own[own.length - 1].ts - YEARS * YEAR;
const kept = own.filter(r => r.ts >= a && r.ts <= b);

// The model of the aquifer without those readings; only this well is filled
const input = { title: 'check', minObservations: 5, minTimeSpan: 5, holdYears: YEARS, check: false };
const plan = planImputation(input, wells as any, [...readings.filter(r => r.wellId !== WELL), ...kept] as any);
const task = plan.tasks.find(t => t.id === `${WELL}|fill`)!;
const model = await assembleModel(input, { id: AQUIFER, name: '' } as any, { id: 'utah' } as any, plan, new Map([[task.id, fillTask(basinOf(plan), task)]]), () => {});
const series = model.data[WELL], i0 = plan.months.indexOf(series.start);
const day = (ts: number) => new Date(ts).toISOString().slice(0, 10);
const level = (ts: number) => series.values[plan.months.findIndex(m => m.slice(0, 7) === day(ts).slice(0, 7)) - i0];
const rmse = (e: number[]) => +Math.sqrt(e.reduce((s, x) => s + x * x, 0) / e.length).toFixed(2);
const first = kept[0], last = kept[kept.length - 1];
const inModel = own.filter(r => Number.isFinite(level(r.ts))), before = inModel.filter(r => r.ts < a), after = inModel.filter(r => r.ts > b);
const errors = (side: typeof before, held: number) => ({ imputed: rmse(side.map(r => level(r.ts) - r.value)), repeat: rmse(side.map(r => held - r.value)) });
const curve = (from: number, to: number) => series.values.flatMap((v, k) => plan.monthTs[i0 + k] >= from && plan.monthTs[i0 + k] <= to ? [[plan.months[i0 + k], v]] : []);

fs.writeFileSync('ends-check.json', JSON.stringify({
  well: wells.find(w => w.id === WELL)!.name, how: series.source,
  kept: kept.map(r => [r.date, r.value]), hidden: [...before, ...after].map(r => [r.date, r.value]),
  before: curve(own[0].ts, first.ts), after: curve(last.ts, own[own.length - 1].ts),
  rmse: { before: errors(before, first.value), after: errors(after, last.value) },
}) + '\n');
