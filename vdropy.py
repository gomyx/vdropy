#!/usr/bin/env python3
"""vdropy: voltage lost along a copper cable run."""
import sys


def calc(length_m, amps, area_mm2):
    """vdropy takes length_m, amps, area_mm2."""
    return round(2*length_m*amps*0.0172/area_mm2, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: vdropy.py length_m amps area_mm2")
    vdropy_in = [float(x) for x in sys.argv[1:]]
    print(calc(*vdropy_in), "volts dropped")
