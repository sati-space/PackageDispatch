def sort(width, height, length, mass):
    bulky_volume_threshold = 1_000_000
    bulky_dim_threshold = 150
    heavy_mass_threshold = 20

    volume = width * height * length

    is_bulky = (
        volume >= bulky_volume_threshold
        or width >= bulky_dim_threshold
        or height >= bulky_dim_threshold
        or length >= bulky_dim_threshold
    )

    is_heavy = mass >= heavy_mass_threshold

    if is_bulky and is_heavy:
        return "REJECTED"
    if is_bulky or is_heavy:
        return "SPECIAL"
    return "STANDARD"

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
        status = "OK" if result == expected else "FAIL"
        print(
            f"{name}: sort({wi}, {he}, {le}, {ma}) = {result} "
            f"(expected: {expected}) -> {status}"
        )