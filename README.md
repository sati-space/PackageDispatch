# Package Dispatch – Sorting Function

This repo contains a Python implementation of the `sort(width, height, length, mass)` function used to dispatch packages into the correct stack based on their dimensions and mass.

## Problem Summary

We classify each package as:

- **Bulky** if:
  - Volume `width * height * length` is **≥ 1,000,000 cm³**, **or**
  - Any dimension is **≥ 150 cm**.

- **Heavy** if:
  - Mass is **≥ 20 kg**.

Using these flags, packages must be routed to one of three stacks:

- `STANDARD` – Not bulky **and** not heavy.
- `SPECIAL` – Bulky **xor** heavy (i.e., bulky or heavy, but not both).
- `REJECTED` – Both bulky **and** heavy.

The function must **return a string** with one of these stack names.

## Implementation

The core function is defined in `main.py`:

```python
def sort(width, height, length, mass):
    BULKY_VOLUME_THRESHOLD = 1_000_000  # cm³
    BULKY_DIM_THRESHOLD = 150           # cm
    HEAVY_MASS_THRESHOLD = 20           # kg

    volume = width * height * length

    is_bulky = (
        volume >= BULKY_VOLUME_THRESHOLD
        or width >= BULKY_DIM_THRESHOLD
        or height >= BULKY_DIM_THRESHOLD
        or length >= BULKY_DIM_THRESHOLD
    )

    is_heavy = mass >= HEAVY_MASS_THRESHOLD

    if is_bulky and is_heavy:
        return "REJECTED"
    if is_bulky or is_heavy:
        return "SPECIAL"
    return "STANDARD"
```

This function does **no I/O** and only returns the stack name.

## How to Run

From the Replit shell:

```shell
python main.py
```

The `__main__` block in `main.py` executes several sanity tests and prints their results.

## Sanity Tests

In `main.py`, the following tests are executed when the file is run directly:

```python
if __name__ == "__main__":
tests = [
    ("tiny light box (standard)", 10, 10, 10, 1, "STANDARD"),
    ("bulky by volume",           100, 100, 100, 1, "SPECIAL"),
    ("bulky by dimension",        150, 10, 10, 1, "SPECIAL"),
    ("heavy only",                10, 10, 10, 20, "SPECIAL"),
    ("bulky+heavy (volume)",      100, 100, 100, 20, "REJECTED"),
    ("bulky+heavy (dimension)",   200, 10, 10, 25, "REJECTED"),
]

for name, wi, he, le, ma, expected in tests:
    result = sort(wi, he, le, ma)
    print(f"{name}: = {result}")
```

Example output:

```shell
tiny light box (standard): = STANDARD
bulky by volume: = SPECIAL
bulky by dimension: = SPECIAL
heavy only: = SPECIAL
bulky+heavy (volume): = REJECTED
bulky+heavy (dimension): = REJECTED
```

These calls demonstrate the behavior of `sort` for standard, special, and rejected packages while keeping the function itself pure (returning only the stack name as a string).
