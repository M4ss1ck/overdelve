"""Reference for how numbers are displayed. The C# core must match tests/test_bignum_format.py."""

NAMED = ["", "k", "M", "B", "T"]


def suffix(group: int) -> str:
    """Suffix for 1000**group: k, M, B, T, aa..zz, aaa..zzz, ..."""
    if group < len(NAMED):
        return NAMED[group]
    index, length = group - len(NAMED), 2
    while index >= 26**length:
        index -= 26**length
        length += 1
    letters = ""
    for _ in range(length):
        index, letter = divmod(index, 26)
        letters = chr(97 + letter) + letters
    return letters


def format_number(mantissa: float, exponent: int = 0) -> str:
    """Format mantissa * 10**exponent to 3 significant digits, rounded down.

    Rounding down means the game never shows a price as affordable when it is not.
    """
    if mantissa < 0:
        return "-" + format_number(-mantissa, exponent)
    if mantissa == 0:
        return "0"
    digits, power = f"{mantissa:.12e}".split("e")
    exponent += int(power)
    if exponent < 0:
        return "0"
    significant = digits.replace(".", "")[:3]
    whole = exponent % 3 + 1
    group = exponent // 3
    text = significant[:whole]
    if group > 0 and whole < 3:
        text += "." + significant[whole:]
    return text + suffix(group)
