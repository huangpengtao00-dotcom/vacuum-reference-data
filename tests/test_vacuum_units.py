"""Checks every factor in python/vacuum_units.py against the NIST matrices in data/units,
to the precision NIST prints (half a unit in the last printed digit)."""
import csv, os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'python'))
import vacuum_units as V

P_IDS = {'Pa': 'pa', 'mbar': 'mbar', 'Torr (mm Hg)': 'torr', 'Torr': 'torr', 'psi': 'psi', 'atm': 'atm', 'in H2O': 'inh2o', 'in Hg': 'inhg'}
L_IDS = {'mbar l/s': 'mbarl', 'Pa m3/s': 'pam3', 'Torr l/s': 'torrl', 'atm cc/s': 'atmcc', 'sccm': 'sccm', 'slm': 'slm'}


def tol(cell):
    """Half a unit in the last digit NIST prints, e.g. '0.001689' -> 5e-7, '7.50062E-3' -> 5e-9."""
    m, _, e = cell.upper().partition('E')
    d = len(m.split('.')[1]) if '.' in m else 0
    return 0.5 * 10 ** (-d) * 10 ** int(e or 0)


def rows(name):
    with open(os.path.join(ROOT, 'data', 'units', name), encoding='utf-8') as f:
        return list(csv.reader(f))


class NistMatrices(unittest.TestCase):
    def check(self, name, ids, conv):
        r = rows(name); head = r[0][1:]; n = 0
        for line in r[1:]:
            for col, cell in zip(head, line[1:]):
                want = float(cell); got = conv(1, ids[line[0]], ids[col])
                self.assertLessEqual(abs(got - want), tol(cell) * 1.0001, (line[0], col, got, want)); n += 1
        return n

    def test_pressure(self):
        self.assertEqual(self.check('pressure-conversion-nist.csv', P_IDS, V.convert_pressure), 49)

    def test_leak_rate(self):
        self.assertEqual(self.check('leak-rate-conversion-nist.csv', L_IDS, V.convert_leak_rate), 36)


class Classes(unittest.TestCase):
    def test_tightness(self):
        self.assertEqual(V.tightness_class(1e-9), 'gas tight')
        self.assertEqual(V.tightness_class(1e-7), 'virus tight')   # limit is "below", so 1e-7 itself is the next class
        self.assertEqual(V.tightness_class(1e-11), 'absolute tight')
        self.assertIsNone(V.tightness_class(0.05))

    def test_ranges(self):
        self.assertEqual(V.vacuum_range(1013.25), 'atmospheric')
        self.assertEqual(V.vacuum_range(10), 'rough vacuum')
        self.assertEqual(V.vacuum_range(1e-5), 'high vacuum')
        self.assertEqual(V.vacuum_range(1e-9), 'ultra-high vacuum')

    def test_gauge(self):
        self.assertAlmostEqual(V.gauge_to_absolute(-0.098e6), 3325.0)


if __name__ == '__main__':
    unittest.main()
