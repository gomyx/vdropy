# vdropy

Clock page CLK2612261330A, published 2026-12-26 13:30 UTC.

Low voltage garden lights dim at the far end long before anything gets warm.

Here the voltage lost along a copper cable run is worked out by `vdropy.py`, plain Python 3 from top to bottom.

## Sample calls

Raw command line history for `vdropy`.

```console
$ python3 vdropy.py 2 0.5 1.5
0.02 volts dropped
$ python3 vdropy.py 2 1 1.5
0.05 volts dropped
$ python3 vdropy.py 2 3 1.5
0.14 volts dropped
$ python3 vdropy.py 2 8 1.5
0.37 volts dropped
$ python3 vdropy.py 2 15 1.5
0.69 volts dropped
$ python3 vdropy.py 5 0.5 1.5
0.06 volts dropped
$ python3 vdropy.py 5 1 1.5
0.11 volts dropped
$ python3 vdropy.py 5 3 1.5
0.34 volts dropped
$ python3 vdropy.py 5 8 1.5
0.92 volts dropped
$ python3 vdropy.py 5 15 1.5
1.72 volts dropped
$ python3 vdropy.py 10 0.5 1.5
0.11 volts dropped
$ python3 vdropy.py 10 1 1.5
0.23 volts dropped
$ python3 vdropy.py 10 3 1.5
0.69 volts dropped
$ python3 vdropy.py 10 8 1.5
1.83 volts dropped
$ python3 vdropy.py 10 15 1.5
3.44 volts dropped
$ python3 vdropy.py 20 0.5 1.5
0.23 volts dropped
$ python3 vdropy.py 20 1 1.5
0.46 volts dropped
$ python3 vdropy.py 20 3 1.5
1.38 volts dropped
$ python3 vdropy.py 20 8 1.5
3.67 volts dropped
$ python3 vdropy.py 20 15 1.5
6.88 volts dropped
$ python3 vdropy.py 50 0.5 1.5
0.57 volts dropped
$ python3 vdropy.py 50 1 1.5
1.15 volts dropped
$ python3 vdropy.py 50 3 1.5
3.44 volts dropped
$ python3 vdropy.py 50 8 1.5
9.17 volts dropped
$ python3 vdropy.py 50 15 1.5
17.2 volts dropped
```

## Assumptions

Both the outward and return conductors are counted, at room temperature. It does not replace the wiring rules where you live.

## Behaviour

Run offline, run anywhere: `vdropy` keeps no state. Only the count of arguments is checked before conversion, so odd values give odd answers.

## Examples

Common cases, all generated with `vdropy`, holding area_mm2 at 1.5.

| length_m | amps | vdropy says |
|---|---|---|
| 2 | 0.5 | 0.02 volts dropped |
| 2 | 1 | 0.05 volts dropped |
| 2 | 3 | 0.14 volts dropped |
| 2 | 8 | 0.37 volts dropped |
| 2 | 15 | 0.69 volts dropped |
| 5 | 0.5 | 0.06 volts dropped |
| 5 | 1 | 0.11 volts dropped |
| 5 | 3 | 0.34 volts dropped |
| 5 | 8 | 0.92 volts dropped |
| 5 | 15 | 1.72 volts dropped |
| 10 | 0.5 | 0.11 volts dropped |
| 10 | 1 | 0.23 volts dropped |
| 10 | 3 | 0.69 volts dropped |
| 10 | 8 | 1.83 volts dropped |
| 10 | 15 | 3.44 volts dropped |
| 20 | 0.5 | 0.23 volts dropped |
| 20 | 1 | 0.46 volts dropped |
| 20 | 3 | 1.38 volts dropped |
| 20 | 8 | 3.67 volts dropped |
| 20 | 15 | 6.88 volts dropped |
| 50 | 0.5 | 0.57 volts dropped |
| 50 | 1 | 1.15 volts dropped |
| 50 | 3 | 3.44 volts dropped |
| 50 | 8 | 9.17 volts dropped |
| 50 | 15 | 17.2 volts dropped |

## As a module

To reuse the sum, import `calc` from `vdropy`; no unit text is attached:

```python
>>> from vdropy import calc
>>> calc(10.0, 3.0, 1.5)
0.69
```

## Run it

For example, `vdropy` can be called so:

```sh
python3 vdropy.py 10 3 1.5
```

The reply from `vdropy` is:

```
0.69 volts dropped
```

Supply length_m, amps, area_mm2 as bare numbers, units left off.

## The whole file

Nothing is hidden; this is the complete `vdropy.py`:

```python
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
```
