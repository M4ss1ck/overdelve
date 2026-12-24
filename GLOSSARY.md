# Overdelve

An offline, desktop-first idle tycoon game with roguelite runs. The player runs an adventuring guild: adventurers clear dungeons, and heroes run the operation.

## Language

### Map

**Planet**:
A themed group of five Dungeons. There are ten, and later ones stay hidden until earned.
_Avoid_: World, continent, map

**Depth**:
How many Floors a Planet's Dungeons can have: 20, then 50, then 100.
_Avoid_: Size, tier

### Production

**Dungeon**:
A self-contained business with its own Floors, one Porters' Lodge and one Trading House.
_Avoid_: Mine, level, stage

**Floor**:
One layer of a Dungeon where Adventurers fight Monsters for Loot.
_Avoid_: Shaft, level, room

**Porters' Lodge**:
The building whose Porters collect Loot from every Floor of a Dungeon and bring it to its Trading House.
_Avoid_: Caravan, elevator, lift, hoist

**Porter**:
A nameless worker of a Porters' Lodge who goes from Floor to Floor collecting Loot.
_Avoid_: Collector, hauler, courier

**Trading House**:
The building in a Dungeon where collected Loot is sold for Planet Gold.
_Avoid_: Guild Hall, warehouse, shop, market

**Merchant**:
A nameless worker of a Trading House who sells Loot.
_Avoid_: Trader, seller

**Guild**:
The player's whole business, across every Planet. It is not a Station.
_Avoid_: Company, Guild Hall

**Station**:
Any Floor, Porters' Lodge or Trading House: a thing that can be levelled, from 1 to 200.
_Avoid_: Building, facility, unit

**Bottleneck**:
The Station whose throughput currently limits a Dungeon's income.

**Adventurer**:
A nameless worker who fights Monsters on a Floor for their Loot. Adventurers have no Element.
_Avoid_: Miner, unit, hero

**Monster**:
What Adventurers fight on a Floor. Monsters show a Floor's output and have no rules of their own; a Boss is not a Monster.
_Avoid_: Enemy, mob, creature

**Steward**:
A nameless hire that keeps one Station working without the player.
_Avoid_: Manager, administrator, hero

**Hero**:
A unique named character from a curated list, earned by passing milestones and deployed by the player. Each has passive and triggered abilities.
_Avoid_: Manager, administrator, adventurer

**Combatant**:
A Hero type stationed on one Floor, who also fights that Dungeon's Boss. Their triggered ability affects that Floor; their passives have their own Reach.

**Support**:
A Hero type deployed to a Dungeon, boosting its Floors and Porters' Lodge.

**Administrator**:
A Hero type deployed to a Trading House or a Planet, improving sales, costs and automation.
_Avoid_: Manager, steward

**Star**:
A permanent improvement to a Hero's abilities, earned by completing a Deed. A Hero has up to five.

**Deed**:
A personal goal of one Hero that grants a Star.
_Avoid_: Quest, achievement, mission

**Seal**:
A barrier after every tenth Floor except the last. It costs Planet Gold to break and then takes time to open.
_Avoid_: Barrier, gate, lock

**Block**:
Ten consecutive Floors between two Seals, sharing one Weakness.
_Avoid_: Wing, zone, section

**Loot**:
What Monsters drop and Adventurers gather. It has no use until the Trading House sells it.
_Avoid_: Ore, resource, drops

### Pairings and equipment

**Element**:
One of five affinities arranged in a circle, each beating one and losing to one. Every Hero, Block and Boss has exactly one.
_Avoid_: Type, tag, class

**Weakness**:
The Element that beats a Block or Boss. It is drawn again for each Run and shown before the Run starts.
_Avoid_: Vulnerability, counter

**Pairing**:
The match between a Hero's Element and a Floor or Boss they affect: good, neutral or bad.
_Avoid_: Matchup, synergy

**Reach**:
The set of Floors one Hero ability affects: their own Floor, specific Floors, the Block or the whole Dungeon.
_Avoid_: Range, area, scope

**Equipment**:
Permanent items worn by Heroes, one each in the Weapon, Armour and Trinket slots.
_Avoid_: Gear, loot, relic

**Rarity**:
How strong and scarce a piece of Equipment or a Boon is: Common, Rare, Epic or Legendary.
_Avoid_: Tier, grade, star

**Merge**:
Turning three copies of one item at one Rarity into a single copy at the next Rarity.
_Avoid_: Fuse, craft, upgrade

**Chest**:
A container of random Equipment, earned from Seals and Bosses. It never contains Heroes.
_Avoid_: Lootbox, crate

### Roguelite

**Run**:
The life of a Dungeon between two resets. Every Dungeon is always in exactly one Run.
_Avoid_: Attempt, expedition, session

**Boon**:
An upgrade picked from random offers each time a Station gains 50 levels. It belongs to that Station and is lost when the Run ends.
_Avoid_: Perk, relic, card, upgrade

**Capstone**:
The Boon offered when a Station reaches its max level. It is also lost when the Run ends, but later Runs can offer one of a higher Rarity.
_Avoid_: Permanent upgrade, ultimate

**Standing Order**:
A rule the player sets so that Boons are picked, or levels bought, automatically.
_Avoid_: Auto-pick, macro, preset

**Boss**:
The gate at the end of a Run. Losing to it costs nothing; beating it lets the player end the Run for its reward.
_Avoid_: Barrier, final floor

**Tag**:
A theme carried by a Boon, such as Greed or Swift. Enough Boons with one Tag in a Dungeon give a bonus to all of it.
_Avoid_: Element, set, category

**Rank**:
How many Runs of a Dungeon have been completed, up to 10. It raises that Dungeon's income and the Rarity of its Boons. Each Depth has a Rank ceiling.
_Avoid_: Prestige, level, ascension

### Currencies

**Planet Gold**:
The currency earned and spent on one Planet only. Every Planet has its own.
_Avoid_: Cash, coins, money

**Renown**:
The permanent currency paid when a Run ends, spent on the Renown Tree.
_Avoid_: Prestige points, XP

**Renown Tree**:
The set of permanent improvements to the whole Guild.
_Avoid_: Skill tree, research

**Gem**:
A rare currency earned from milestones, spent on Boon rerolls, opening Seals at once and boosts.
_Avoid_: Super cash, diamond, premium currency
