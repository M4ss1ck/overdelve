# Big numbers are a mantissa and an exponent

Amounts are stored as a double mantissa and an integer exponent. A plain double stops near 1e308, while the display goes to zz (about 1e2040) and beyond, and future Planets multiply prices by 1,000 each. Whole-number big integers are exact but slow at this size, and nobody can see the difference at three displayed digits.

## Consequences

About 15 digits are kept, so adding a tiny amount to a huge one changes nothing. Counts that must be exact, such as Gems, levels and items, stay ordinary integers.
