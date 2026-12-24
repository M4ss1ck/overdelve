# Overdelve: agent rules

Offline idle tycoon with roguelite Runs. Desktop first, Godot 4.8 with C#. The repo holds the design and an economy simulation; the C# projects do not exist yet.

## Read before working

- `GLOSSARY.md`: before naming anything. Use its terms in code, UI text and docs, and add a term there before using a new one.
- `docs/game-rules.md`: before changing or implementing any mechanic. Update it in the same change as the mechanic.
- `docs/adr/`: before changing architecture, number storage, Run structure, Ranks or anything the player sees.

## Architecture

- `core/` (plain .NET library) owns every rule. `core.tests/` tests it. `game/` (Godot) shows state and sends player commands to `core/`. References point one way: `game/` → `core/`.
- Time and randomness enter `core/` as arguments (elapsed seconds, a seeded generator), so every result can be replayed.
- Online and offline progress use the same function: advancing 8 hours in one call matches advancing it in small steps when the player does nothing.
- Balance values are read from `balance/`. Content (Heroes, Boons, Equipment, Planets) is data, so adding one needs no code change.
- Saves carry a version number, and each format change ships with a migration and a test that loads an old save.

## Numbers

- Currency, prices, output and Boss health use the big-number type. Levels, Gems and item counts are integers.
- Display follows `tools/bignum_format.py`; port the cases in `tests/test_bignum_format.py` to the C# version.

## Checks

```bash
python3 -m unittest discover -s tests   # every change, under 2 seconds
python3 tools/economy_sim.py            # every change to balance/ or progression rules
```

`economy_sim.py` exits 1 when a pacing target is missed. After changing a cost or reward, run it with `--tune`, then again without, and with `--rush 3`, which should be slower than normal play. Targets are the player promise: change them only when the user asks.

## Design guardrails

- Being away never costs the player anything.
- Anything repeated across 100 Floors needs a bulk action or a Standing Order in the same change.
- Every Station level gives at least 1.5% more output.
