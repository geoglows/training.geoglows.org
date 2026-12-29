// Fill two wells of the Utah Sample Data with the app's own code: one with the first 10 years of its readings hidden, and one with the
// last 10. Writes ends-check.json for imputation.py. From this folder, with the aquiferx repo beside this one:
//   ../../../aquiferx/node_modules/.bin/esbuild ends-check.ts --bundle --platform=node --format=esm --outfile=raw/ends-check.mjs
//   node raw/ends-check.mjs
import * as fs from 'fs';
import { planImputation, basinOf, fillTask, assembleModel } from '../../../aquiferx/services/imputationPipeline';

const DIR = '../../../aquiferx/public/data/utah', YEARS = 10, YEAR = 365.25 * 864e5;
const TESTS = { before: ['17', '374617113470601'], after: ['2', '403632112214101'] };   // aquifer and well

const csv = (file: string) => {
  const [head, ...rows] = fs.readFileSync(`${DIR}/${file}`, 'utf8').trim().split(/\r?\n/);
  const names = head.split(',');
  return rows.map(r => {
    const cells = (r.match(/("([^"]|"")*"|[^,]*)(,|$)/g) ?? []).map(c => c.replace(/,$/, '').replace(/^"|"$/g, ''));
    return Object.fromEntries(names.map((n, i) => [n, cells[i]])) as Record<string, string>;
  });
};
const rmse = (e: number[]) => +Math.sqrt(e.reduce((s, x) => s + x * x, 0) / e.length).toFixed(2);

const out: Record<string, unknown> = {};
for (const [side, [aquifer, well]] of Object.entries(TESTS)) {
  const wells = csv('wells.csv').filter(w => w.aquifer_id === aquifer).map(w => ({ id: w.well_id, name: w.well_name, aquiferId: aquifer }));
  const readings = csv('data_wte.csv').filter(r => r.aquifer_id === aquifer && r.value !== '').map(r => {
    const [m, d, y] = r.date.split('/');
    return { wellId: r.well_id, date: `${y}-${m.padStart(2, '0')}-${d.padStart(2, '0')}`, value: +r.value, dataType: 'wte' };
  });
  const own = readings.filter(r => r.wellId === well).map(r => ({ ...r, ts: Date.parse(r.date) })).sort((a, b) => a.ts - b.ts);
  const hide = side === 'before' ? (ts: number) => ts < own[0].ts + YEARS * YEAR : (ts: number) => ts > own[own.length - 1].ts - YEARS * YEAR;
  const kept = own.filter(r => !hide(r.ts)), hidden = own.filter(r => hide(r.ts));

  // The model of the aquifer without those readings; only this well is filled
  const input = { title: 'check', minObservations: 5, minTimeSpan: 5, holdYears: YEARS, check: false };
  const plan = planImputation(input, wells as any, [...readings.filter(r => r.wellId !== well), ...kept] as any);
  const task = plan.tasks.find(t => t.id === `${well}|fill`)!;
  const model = await assembleModel(input, { id: aquifer, name: '' } as any, { id: 'utah' } as any, plan, new Map([[task.id, fillTask(basinOf(plan), task)]]), () => {});
  const series = model.data[well], i0 = plan.months.indexOf(series.start);
  const level = (date: string) => series.values[plan.months.findIndex(m => m.slice(0, 7) === date.slice(0, 7)) - i0];
  const end = side === 'before' ? kept[0] : kept[kept.length - 1];       // the reading repeated without imputation
  const [from, to] = side === 'before' ? [own[0].ts, end.ts] : [end.ts, own[own.length - 1].ts];
  const inModel = hidden.filter(r => Number.isFinite(level(r.date)));
  out[side] = {
    well: wells.find(w => w.id === well)!.name.trim(), kept: kept.map(r => [r.date, r.value]), hidden: hidden.map(r => [r.date, r.value]),
    imputed: series.values.flatMap((v, k) => plan.monthTs[i0 + k] >= from && plan.monthTs[i0 + k] <= to ? [[plan.months[i0 + k], v]] : []),
    n: inModel.length, rmse: { imputed: rmse(inModel.map(r => level(r.date) - r.value)), repeat: rmse(inModel.map(r => end.value - r.value)) },
  };
}
fs.writeFileSync('ends-check.json', JSON.stringify(out) + '\n');
