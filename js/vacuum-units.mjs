// Vacuum unit conversion: pressure, leak rate, Leybold tightness classes and vacuum ranges.
// Factors: NIST "Pressure and gas flow unit conversions"; at (kgf/cm2) from the Leybold glossary of units;
// bar, kPa, MPa, mTorr and lusec by definition.
// Online tools by Mibay Vacuum: https://www.mbvacuum.com/vacuum-pressure-unit-converter
//                               https://www.mbvacuum.com/leak-rate-unit-converter

export const STANDARD_ATMOSPHERE_PA = 101325;

// pascal per unit
export const PRESSURE_PA = {
  pa: 1, kpa: 1e3, mpa: 1e6, hpa: 100, mbar: 100, bar: 1e5,
  torr: 133.3224, mtorr: 0.1333224, micron: 0.1333224, mmhg: 133.3224,
  atm: 101325, at: 98066.5, 'kgf/cm2': 98066.5,
  psi: 6894.757, inhg: 3386.389, inh2o: 249.0889,
};

// mbar l/s per unit
export const LEAK_MBAR_L_S = {
  mbarl: 1, pam3: 10, torrl: 1.333224, atmcc: 1.01325,
  sccm: 1.01325 / 60, slm: (1.01325 / 60) * 1000, lusec: 1.333224e-3,
};

// Leybold, Basics of leak detection: a leak below the limit (mbar l/s) is classified as ...
export const TIGHTNESS_CLASSES = [
  [1e-10, 'absolute tight'], [1e-7, 'gas tight'], [1e-6, 'virus tight'],
  [1e-5, 'oil tight'], [1e-3, 'vapor tight'], [1e-2, 'water tight'],
];

// Leybold, Units and ranges of pressure (mbar)
export const VACUUM_RANGES = [[1, 'rough vacuum'], [1e-3, 'medium vacuum'], [1e-7, 'high vacuum'], [0, 'ultra-high vacuum']];

export function convertPressure(value, from, to) {
  return (value * PRESSURE_PA[from.toLowerCase()]) / PRESSURE_PA[to.toLowerCase()];
}

export function convertLeakRate(value, from, to) {
  return (value * LEAK_MBAR_L_S[from.toLowerCase()]) / LEAK_MBAR_L_S[to.toLowerCase()];
}

export function tightnessClass(mbarLs) {
  for (const [limit, name] of TIGHTNESS_CLASSES) if (mbarLs < limit) return name;
  return null;
}

export function vacuumRange(mbar) {
  if (mbar > 1000) return 'atmospheric';
  for (const [lower, name] of VACUUM_RANGES) if (mbar >= lower) return name;
  return VACUUM_RANGES[VACUUM_RANGES.length - 1][1];
}

export function gaugeToAbsolute(gaugePa, ambientPa = STANDARD_ATMOSPHERE_PA) {
  return ambientPa + gaugePa;
}
