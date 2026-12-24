# Overdelve: game rules v1

Terms are defined in `GLOSSARY.md`. Tuned numbers live in `balance/economy.json`; numbers marked *untested* are starting proposals the simulation does not cover.

**Outcome this design is judged on:** first Run in about 20 minutes, Planet 1 cleared in 2 to 3 days, all ten Planets open in about 6 months of daily check-ins. Reference game: Idle Miner Tycoon.

## 1. Production

- Adventurers fight Monsters for Loot on each Floor, the Porters' Lodge collects it, the Trading House sells it for Planet Gold. Dungeon income is the smallest of the three rates, times that Dungeon's Rank bonus and the Renown bonus.
- Fights with Monsters are visual: they show a Floor's output and cannot be lost. Only the Boss fight has rules (section 3).
- Opening a Floor also raises the base capacity (and level price) of the Porters' Lodge and Trading House, so 200 levels are enough at any Depth.
- A Station works by itself when it has a Steward or a Hero. Otherwise the player taps it.
- Every unlocked Dungeon runs at the same time.

## 2. Levels

- Stations go from level 1 to 200. Every level raises output by at least 1.5%, shown on the button before buying. Behind that number, a level improves one of: speed, capacity, number of workers (Adventurers, Porters or Merchants).
- Levels 50, 100 and 150 each give a Boon. Level 200 gives the Capstone.
- Buy sizes: x1, x10, to next Boon, max.

## 3. Runs

1. Before a Run, the Weakness of every Block and of the Boss is drawn and shown. Each Planet favours two Elements.
2. Open all Floors of the current Depth, breaking a Seal after every tenth Floor except the last.
3. Fight the Boss: 60 seconds, Floors and Combatants deal damage by themselves, the player times triggered abilities. Losing costs nothing and can be retried at once.
4. After winning, end the Run now or stay. Renown paid is the base amount times (1 + share of Stations at level 200), so up to double.

Ending a Run resets Floors, levels, Boons, Seals and Stewards. It keeps Planet Gold, Heroes, Equipment, Rank, Renown and Gems.

### Rank and Depth

| Depth | Opens when | Ranks earned here |
|---|---|---|
| 20 Floors | Planet opens | 1 to 2 |
| 50 Floors | all 5 Bosses of the Planet beaten once | 3 to 5 |
| 100 Floors | all 5 Dungeons at Rank 5 | 6 to 10 |

- Each Rank doubles that Dungeon's income and improves Boon Rarity. The Boss grows 3x per Rank.
- At the Rank ceiling the Boss is closed and the Dungeon keeps earning. When the Planet deepens, a waiting Dungeon deepens in place; every other Dungeon deepens at its next Run.
- At Rank 10 the Run never ends.

### Planets

- A Dungeon opens for Planet Gold once the previous Dungeon's Boss is beaten.
- Three Bosses beaten reveal the next Planet. All five open it. Hidden Planets are not shown at all.

## 4. Boons

- Choose 1 of 3. Rarity: Common, Rare, Epic, Legendary, with better odds at higher Rank.
- Boons wait in a queue. They never pause the game and are lost if the Run ends first.
- Each Boon has one Tag. Collecting 3, 6 or 10 of a Tag in a Dungeon gives a bonus to all of it (*untested*).
- Average output effect: x2 per Boon, x3 for the Capstone. New Boons must keep that average.
- **Standing Orders** unlock at the first Rank 2, before any 50-Floor Run. They pick Boons by rule and buy levels on Dungeons the player selects. Boons of Epic or better can be set to always ask.

A 20-Floor Run contains 88 picks, a 50-Floor Run 208, a 100-Floor Run 408.

## 5. Heroes

- One roster for all Planets, 20 Heroes in v1, more with each update. Earned from milestones only.
- Growth: XP while deployed (no cap, slowing gains, counts while offline) and up to 5 Stars from Deeds.
- Heroes move freely and at once. Cooldowns move with them. A Hero is in one place at a time.

| Type | Deployed to | Covers |
|---|---|---|
| Combatant | one Floor | fighting: that Floor's output, Boss damage |
| Support | one Dungeon | Floors and Porters' Lodge |
| Administrator | one Trading House or one Planet | sales, prices, automation |

- Every ability declares its Reach. A Combatant's triggered ability always covers its own Floor; passives may cover specific Floors, the Block or the Dungeon.
- Only Combatants deployed in a Dungeon fight its Boss.

### Pairings

- Five Elements in a circle: A beats B beats C beats D beats E beats A. Every Hero, Block and Boss has one. Adventurers have none.
- For each Floor an ability touches, its bonus is multiplied: good 2, neutral 1, bad 0.75. Supports and Administrators use 1.25, 1 and 1 (*untested*).
- The multiplier applies to the bonus, not to the Floor. Example: a +100% ability gives +200%, +100% or +75%. A bad Pairing is still better than no Hero.

## 6. Equipment

- Slots: Weapon (triggered ability, Boss damage), Armour (passives), Trinket (Pairing bonus or cooldown). Epic and Legendary items add one special effect.
- Three copies at the same Rarity Merge into the next: 27 Commons make one Legendary.
- Permanent, freely movable, no inventory limit. One-click Merge, Equip Best, and item locks.

| Source | Reward |
|---|---|
| Seal broken, once per Run each | small Chest: 70% Common, 25% Rare, 5% Epic (*untested*) |
| Boss beaten | large Chest: 40 / 40 / 17 / 3% (*untested*) |
| Big milestone | one specific item |

Ten Chests without Epic or better make the next one Epic or better (*untested*).

## 7. Currencies

| Currency | Earned | Spent |
|---|---|---|
| Planet Gold (10 kinds) | Trading Houses of that Planet | levels, Floors, Seals, Stewards, Dungeons |
| Renown | ending Runs | Renown Tree |
| Gems | milestones | Boon rerolls, finishing Seals, boosts |

Nothing is sold for real money in v1. The Renown Tree covers income, keeping Stewards through resets, longer offline time (8 up to 24+ hours) and Standing Orders options.

## 8. Time and saving

- Offline: automated Stations earn 100% for up to 8 hours. Seal timers and Hero XP continue. Buying, Boons and Bosses wait for the player.
- Seal timers run from 2 minutes (first) to 8 hours (ninth); a 100-Floor Run contains 24.7 hours of them.
- Turning the clock back earns nothing. Turning it forward is limited only by the offline cap, because v1 has no server.
- Local saves, with the previous save kept as a backup.

## 9. Numbers

`999, 1.00k, 1.00M, 1.00B, 1.00T, 1.00aa, 1.00ab … 1.00zz, 1.00aaa`. Three significant digits, rounded down so nothing unaffordable looks affordable. 1aa is 1,000T.

## 10. Still open

Content: the 20 Heroes and their abilities, the Boon and Tag list, Renown Tree nodes, equipment list, milestone rewards, Gem amounts, Steward prices.
Theme: names for Elements, Planets and currencies.
