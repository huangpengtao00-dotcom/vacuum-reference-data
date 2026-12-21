// node tests/test_js.mjs — same NIST checks for js/vacuum-units.mjs (to the precision NIST prints)
import { readFileSync } from 'node:fs';
import { convertPressure, convertLeakRate, tightnessClass, vacuumRange, gaugeToAbsolute } from '../js/vacuum-units.mjs';
const tol = c => { const [m, e = '0'] = c.toUpperCase().split('E'); const d = m.includes('.') ? m.split('.')[1].length : 0; return 0.5 * 10 ** -d * 10 ** +e; };
const ids = { 'Pa': 'pa', 'mbar': 'mbar', 'Torr (mm Hg)': 'torr', 'Torr': 'torr', 'psi': 'psi', 'atm': 'atm', 'in H2O': 'inh2o', 'in Hg': 'inhg',
  'mbar l/s': 'mbarl', 'Pa m3/s': 'pam3', 'Torr l/s': 'torrl', 'atm cc/s': 'atmcc', 'sccm': 'sccm', 'slm': 'slm' };
let n = 0, bad = 0;
for (const [file, conv] of [['pressure-conversion-nist.csv', convertPressure], ['leak-rate-conversion-nist.csv', convertLeakRate]]) {
  const r = readFileSync(new URL('../data/units/' + file, import.meta.url), 'utf8').trim().split('\n').map(l => l.split(','));
  const head = r[0].slice(1);
  for (const line of r.slice(1)) head.forEach((c, i) => { const want = +line[i + 1], got = conv(1, ids[line[0]], ids[c]); n++; if (Math.abs(got - want) > tol(line[i + 1]) * 1.0001) { bad++; console.log('FAIL', line[0], c, got, want); } });
}
const eq = (a, b) => { n++; if (a !== b) { bad++; console.log('FAIL', a, b); } };
eq(tightnessClass(1e-9), 'gas tight'); eq(tightnessClass(1e-7), 'virus tight'); eq(tightnessClass(0.05), null);
eq(vacuumRange(1013.25), 'atmospheric'); eq(vacuumRange(1e-9), 'ultra-high vacuum'); eq(gaugeToAbsolute(-0.098e6), 3325);
console.log(`${n - bad}/${n} passed`); process.exit(bad ? 1 : 0);
