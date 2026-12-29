// Fill one well of the Utah Sample Data with 5 years of its readings hidden, with the app's own code, as the check of
// Impute Gaps does. Writes hidden-check.json for imputation.py. From this folder, with the aquiferx repo beside this one:
//   ../../../aquiferx/node_modules/.bin/esbuild hidden-check.ts --bundle --platform=node --format=esm --outfile=raw/hidden-check.mjs
//   node raw/hidden-check.mjs
import * as fs from 'fs';
import { planImputation, basinOf, fillTask } from '../../../aquiferx/services/imputationPipeline';
import { interpolatePCHIP } from '../../../aquiferx/utils/interpolation';

const DIR = '../../../aquiferx/public/data/utah', AQUIFER = '17', WELL = '373617113415101';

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

const plan = planImputation({ title: 'check', minObservations: 5, minTimeSpan: 5, holdYears: 10, check: true }, wells as any, readings as any);
const target = plan.targets.find(t => t.well.id === WELL)!;
const { from, to } = target.check!;
const fill = fillTask(basinOf(plan), plan.tasks.find(t => t.id === `${WELL}|check`)!)!;
const kept = target.readings.filter(r => r.ts <= from || r.ts >= to), hidden = target.readings.filter(r => r.ts > from && r.ts < to);
const last = kept.filter(r => r.ts <= from).pop()!, next = kept.find(r => r.ts >= to)!;
const day = (ts: number) => new Date(ts).toISOString().slice(0, 10);
const pchip = (ts: number[]) => interpolatePCHIP(kept.map(r => r.ts), kept.map(r => r.value), ts);
const monthOf = (ts: number) => plan.months.findIndex(m => m.slice(0, 7) === day(ts).slice(0, 7));
const rmse = (e: number[]) => +Math.sqrt(e.reduce((a, x) => a + x * x, 0) / e.length).toFixed(2);

fs.writeFileSync('hidden-check.json', JSON.stringify({
  well: target.well.name,
  kept: kept.map(r => [day(r.ts), r.value]),
  hidden: hidden.map(r => [day(r.ts), r.value]),
  mclnn: plan.monthTs.flatMap((ts, i) => ts >= last.ts && ts <= next.ts ? [[day(ts), +fill.inside[i].toFixed(2)]] : []),
  rmse: { mclnn: rmse(hidden.map(r => fill.inside[monthOf(r.ts)] - r.value)), pchip: rmse(pchip(hidden.map(r => r.ts)).map((v, i) => v - hidden[i].value)) },
}) + '\n');
