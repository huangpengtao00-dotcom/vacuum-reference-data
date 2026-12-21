# Vacuum reference data

Open tables and a small converter for everyday vacuum work: **vacuum flange dimensions** (KF / ISO-KF, ISO-K, CF / ConFlat), **pressure units**, **leak rate units**, **helium leak tightness classes** and **vacuum pressure ranges**. Every value carries its source. Maintained by [Mibay Vacuum](https://www.mbvacuum.com) (Xiamen, China).

## Online tools

| Tool | English | Русский |
|---|---|---|
| Vacuum pressure unit converter (mbar, Pa, Torr, micron, psi, inHg, bar, gauge −0.1 MPa to absolute) | [open](https://www.mbvacuum.com/vacuum-pressure-unit-converter) | [открыть](https://www.mbvacuum.com/ru/vacuum-pressure-unit-converter) |
| Leak rate unit converter (mbar·l/s, Pa·m³/s, atm·cc/s, Torr·l/s, sccm, slm, lusec) | [open](https://www.mbvacuum.com/leak-rate-unit-converter) | [открыть](https://www.mbvacuum.com/ru/leak-rate-unit-converter) |
| Vacuum flange sizes: KF, ISO-K and CF tables (CSV and printable PDF) | [open](https://www.mbvacuum.com/vacuum-flange-sizes-dimensions-kf-iso-k-cf) | [открыть](https://www.mbvacuum.com/ru/vacuum-flange-sizes-dimensions-kf-iso-k-cf) |
| Vacuum pump sizing calculator (pumping speed, pump-down time, backing pump) | [open](https://www.mbvacuum.com/vacuum-pump-sizing-calculator) | [открыть](https://www.mbvacuum.com/ru/vacuum-pump-sizing-calculator) |

## Files

| File | What it contains | Source |
|---|---|---|
| [`data/flanges/kf-iso-kf-dimensions.csv`](data/flanges/kf-iso-kf-dimensions.csv) | KF DN 10–50: outer diameter (mm, in), blank flange thickness, clamping ring size, Leybold blank flange numbers | Leybold Full Line Catalog 2025/02 |
| [`data/flanges/kf-iso-kf-bore-weld-stubs-pressure.csv`](data/flanges/kf-iso-kf-bore-weld-stubs-pressure.csv) | KF bore, weld stub tube size, max. pressure with over-pressure ring | MKS ISO-KF technical note |
| [`data/flanges/iso-k-dimensions.csv`](data/flanges/iso-k-dimensions.csv) | ISO-K DN 63–630: outer diameter, clamp thread, Leybold blank flange numbers | Leybold Full Line Catalog 2025/02 |
| [`data/flanges/cf-conflat-dimensions.csv`](data/flanges/cf-conflat-dimensions.csv) | CF DN 16–250: outer / inner diameter, bolt circle, height, holes | Leybold Full Line Catalog 2025/02 |
| [`data/flanges/which-flange-for-which-pressure.csv`](data/flanges/which-flange-for-which-pressure.csv) | Which flange and seal for which pressure and bake-out | Leybold |
| [`data/units/pressure-conversion-nist.csv`](data/units/pressure-conversion-nist.csv) | Pa, mbar, Torr, psi, atm, inH2O, inHg matrix, as printed by NIST | NIST |
| [`data/units/leak-rate-conversion-nist.csv`](data/units/leak-rate-conversion-nist.csv) | mbar·l/s, Pa·m³/s, Torr·l/s, atm·cc/s, sccm, slm matrix, as printed by NIST | NIST |
| [`data/units/pressure-unit-factors.csv`](data/units/pressure-unit-factors.csv) | Pascal per unit for 13 pressure units, with the basis of each factor | NIST, Leybold, definitions |
| [`data/units/leak-rate-unit-factors.csv`](data/units/leak-rate-unit-factors.csv) | mbar·l/s per unit for 7 leak rate units | NIST, definitions |
| [`data/classes/leak-tightness-classes-leybold.csv`](data/classes/leak-tightness-classes-leybold.csv) | Water / vapor / oil / virus / gas / absolute tight limits | Leybold |
| [`data/classes/vacuum-pressure-ranges-leybold.csv`](data/classes/vacuum-pressure-ranges-leybold.csv) | Rough, medium, high and ultra-high vacuum boundaries | Leybold |
| [`python/vacuum_units.py`](python/vacuum_units.py), [`js/vacuum-units.mjs`](js/vacuum-units.mjs) | Converter functions (no dependencies) | — |

## Use

```python
from vacuum_units import convert_pressure, convert_leak_rate, tightness_class, vacuum_range, gauge_to_absolute
convert_pressure(1, 'torr', 'mbar')        # 1.333224
convert_leak_rate(1e-9, 'mbarl', 'atmcc')  # 9.869e-10
tightness_class(5e-8)                      # 'gas tight'
vacuum_range(0.5)                          # 'medium vacuum'
gauge_to_absolute(-0.098e6) / 100          # 33.25 mbar absolute (standard atmosphere)
```

```js
import { convertPressure, convertLeakRate, tightnessClass } from './js/vacuum-units.mjs';
convertPressure(500, 'mtorr', 'mbar');  // 0.6666
convertLeakRate(1, 'pam3', 'sccm');     // 592.15
```

Tests check every factor against the NIST matrices to the precision NIST prints: `python3 -m unittest discover -s tests` and `node tests/test_js.mjs`.

## Notes

- NIST: units containing "atm" assume an ideal gas at 101,325 Pa and 0 °C; sccm is sometimes referred to a different temperature. Leybold notes that 1 mbar·l/s at 20 °C is practically the same leak rate as 1 cm³/s (NTP).
- A leak belongs to a Leybold class only when it is *below* the limit, so a value exactly on a limit falls into the next, looser class.
- Gauge-to-absolute conversion uses the standard atmosphere; the real ambient pressure depends on altitude and weather.
- One NIST cell (slm to Torr·l/s, printed 12.6666637) is rounded to 12.6667 on the web page; the CSV keeps the value shown there.
- Manufacturer names and part numbers identify the source tables only. Mibay Vacuum is not affiliated with Leybold, MKS, Pfeiffer Vacuum or any other manufacturer named here.
- Found an error? Please open an issue with the source.

## Sources

1. NIST, [Pressure and gas flow unit conversions](https://www.nist.gov/pml/owm/metric-si/unit-conversion/pressure-and-gas-flow-unit-conversions)
2. Leybold, [Basics of leak detection](https://www.leybold.com/en/knowledge/vacuum-fundamentals/leak-detection/basics-of-leak-detection)
3. Leybold, [The statutory units used in vacuum technology](https://www.leybold.com/en/knowledge/vacuum-fundamentals/reference/glossary-of-units)
4. Leybold, [Units and ranges of pressure](https://www.leybold.com/en/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/units-and-ranges-of-pressure)
5. Leybold, [Full Line Catalog (Edition 2025/02) — Flanges and Fittings](https://www.leybold.com/content/dam/brands/leybold/downloads/catalogue-chapters-pdf/080_EN_Flange_Fittings.pdf)
6. Leybold, [What are the different types of flanges and what are they made from](https://www.leybold.com/en-us/knowledge/vacuum-fundamentals/vacuum-generation/flange-types-and-materials)
7. MKS Instruments, [ISO-KF Fittings (Series 31) technical note](https://www.mks.com/mam/celum/celum_assets/resources/isokf.pdf)

## License and citation

Data (`data/`): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — please credit "Mibay Vacuum, mbvacuum.com" with a link. Code (`python/`, `js/`, `tests/`): MIT. GitHub's "Cite this repository" button uses [`CITATION.cff`](CITATION.cff).

Related open data from Mibay Vacuum: [vacuum pump part number reference](https://github.com/huangpengtao00-dotcom/vacuum-pump-part-numbers).
