"""Vacuum unit conversion: pressure, leak rate, Leybold tightness classes and vacuum ranges.

Factors: NIST "Pressure and gas flow unit conversions"; at (kgf/cm2) from the Leybold glossary of units;
bar, kPa, MPa, mTorr and lusec by definition. Online tools: https://www.mbvacuum.com/vacuum-pressure-unit-converter
and https://www.mbvacuum.com/leak-rate-unit-converter (Mibay Vacuum).

>>> round(convert_pressure(1, 'torr', 'mbar'), 6)
1.333224
>>> round(convert_leak_rate(1, 'pam3', 'sccm'), 2)
592.15
>>> tightness_class(5e-8)
'gas tight'
>>> vacuum_range(0.5)
'medium vacuum'
>>> round(gauge_to_absolute(-0.098e6) / 100, 2)   # dial gauge -0.098 MPa -> mbar absolute
33.25
"""

STANDARD_ATMOSPHERE_PA = 101325.0

# pascal per unit
PRESSURE_PA = {
    'pa': 1.0, 'kpa': 1e3, 'mpa': 1e6, 'hpa': 100.0, 'mbar': 100.0, 'bar': 1e5,
    'torr': 133.3224, 'mtorr': 0.1333224, 'micron': 0.1333224, 'mmhg': 133.3224,
    'atm': 101325.0, 'at': 98066.5, 'kgf/cm2': 98066.5,
    'psi': 6894.757, 'inhg': 3386.389, 'inh2o': 249.0889,
}

# mbar l/s per unit
LEAK_MBAR_L_S = {
    'mbarl': 1.0, 'pam3': 10.0, 'torrl': 1.333224, 'atmcc': 1.01325,
    'sccm': 1.01325 / 60, 'slm': 1.01325 / 60 * 1000, 'lusec': 1.333224e-3,
}

# Leybold, Basics of leak detection: a leak below the limit (mbar l/s) is classified as ...
TIGHTNESS_CLASSES = [(1e-10, 'absolute tight'), (1e-7, 'gas tight'), (1e-6, 'virus tight'),
                     (1e-5, 'oil tight'), (1e-3, 'vapor tight'), (1e-2, 'water tight')]

# Leybold, Units and ranges of pressure (mbar): RV 1000-1, MV 1-1e-3, HV 1e-3-1e-7, UHV below 1e-7
VACUUM_RANGES = [(1.0, 'rough vacuum'), (1e-3, 'medium vacuum'), (1e-7, 'high vacuum'), (0.0, 'ultra-high vacuum')]


def convert_pressure(value, from_unit, to_unit):
    return value * PRESSURE_PA[from_unit.lower()] / PRESSURE_PA[to_unit.lower()]


def convert_leak_rate(value, from_unit, to_unit):
    return value * LEAK_MBAR_L_S[from_unit.lower()] / LEAK_MBAR_L_S[to_unit.lower()]


def tightness_class(mbar_l_s):
    """Leybold tightness class for a leak rate in mbar l/s, or None if 1e-2 mbar l/s or more."""
    for limit, name in TIGHTNESS_CLASSES:
        if mbar_l_s < limit:
            return name
    return None


def vacuum_range(mbar):
    """Leybold vacuum range name for an absolute pressure in mbar ('atmospheric' above 1000 mbar)."""
    if mbar > 1000:
        return 'atmospheric'
    for lower, name in VACUUM_RANGES:
        if mbar >= lower:
            return name
    return VACUUM_RANGES[-1][1]


def gauge_to_absolute(gauge_pa, ambient_pa=STANDARD_ATMOSPHERE_PA):
    """Absolute pressure (Pa) from a gauge reading relative to ambient (negative = vacuum)."""
    return ambient_pa + gauge_pa


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=False)
