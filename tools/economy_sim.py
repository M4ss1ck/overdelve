"""Simulate a steady player to check the pacing targets of balance/economy.json.

    python3 tools/economy_sim.py             report pacing, exit 1 if a target is missed
    python3 tools/economy_sim.py --tune      re-fit planet hardness to the targets
    python3 tools/economy_sim.py --heroes 2  scale the assumed Hero bonus (sensitivity)
    python3 tools/economy_sim.py --rush 10   keep Porters' Lodge and Trading House 10x ahead (exploit check)

Model limits: Boons give their average value, Tags, Gems and Equipment are not simulated,
older Planets are levelled by Standing Orders during check-ins,
and Hero power is the assumed table heroes.assumed_bonus, applied to the newest open Dungeon.
"""
import argparse
import heapq
import json
import multiprocessing
import os
import pathlib
import sys

PATH = pathlib.Path(__file__).parents[1] / "balance" / "economy.json"
DAY = 86400.0
# (start hour, minutes) of each check-in; day 0 is a single 90 minute evening.
CHECKINS = [(8, 10), (13, 10), (18, 20), (22, 20)]
CLEAR_DAYS = [2.5, 6, 11, 16, 21, 26, 29, 33, 35.5, 38]  # days spent per Planet
FIRST_RUN_MINUTES = 20
TOLERANCE = 0.25
SECONDS_PER_ACTION = 1  # on the newest Planet; older Planets run on Standing Orders


class Tables:
    def __init__(self, cfg):
        s = cfg["station"]
        cap = self.cap = s["level_cap"]
        self.mult, self.spent = [0.0], [0.0, 0.0]
        for level in range(1, cap + 1):
            boons = min(level // s["boon_every"], cap // s["boon_every"] - 1)
            m = level * s["output_growth"] ** (level - 1) * s["boon_output"] ** boons
            self.mult.append(m * (s["capstone_output"] if level == cap else 1))
            # spent[L] is the price of reaching level L from level 1, in base costs
            self.spent.append(self.spent[-1] + s["cost_growth"] ** level)
        f = cfg["floor"]
        self.cost = [f["cost_growth"] ** i for i in range(max(cfg["depths"]))]
        self.out = [f["output_growth"] ** i for i in range(max(cfg["depths"]))]

    def step(self, level):
        return min(self.cap, level + 1 if level < 10 else level - level % 10 + 10)


class Dungeon:
    def __init__(self, cfg, tb, planet, index):
        self.cfg, self.tb, self.index = cfg, tb, index
        self.rank, self.depth, self.opened = 0, cfg["depths"][0], index == 0
        self.c0 = cfg["planet"]["cost_scale"] ** planet * cfg["dungeon"]["cost_scale"] ** index
        self.o0 = self.c0 / (cfg["floor"]["base_payback_s"]
                             * cfg["dungeon"]["hardness_growth"] ** index)
        self.reset()

    def ceiling(self):
        return self.cfg["rank"]["ceiling_by_depth"][self.cfg["depths"].index(self.depth)]

    def reset(self):
        self.levels, self.heap = [], []
        self.cost_sum = self.out_sum = self.power = 0.0
        self.lane = [1, 1]
        self.seal_ready = None
        self.add_floor()

    def add_floor(self):
        i = len(self.levels)
        self.levels.append(1)
        self.cost_sum += self.tb.cost[i]
        self.out_sum += self.tb.out[i]
        self.power += self.tb.out[i]
        self.seal_ready = None
        self.push(i)

    def push(self, i):
        level, tb = self.levels[i], self.tb
        if level < tb.cap:
            to = tb.step(level)
            gain = tb.out[i] * (tb.mult[to] - tb.mult[level])
            cost = tb.cost[i] * (tb.spent[to] - tb.spent[level])
            heapq.heappush(self.heap, (-gain / cost, i, to, gain, cost))

    def lanes(self):
        share = self.cfg["lane"]["capacity_share"] * self.out_sum
        return [share * self.tb.mult[level] for level in self.lane]

    def flow(self, hero):
        return min(self.power * hero, *self.lanes())

    def boss_beaten(self, bonus, hero):
        """bonus is Rank and Renown income together."""
        if len(self.levels) < self.depth:
            return False
        need = (self.out_sum * self.tb.mult[self.cfg["boss"]["first_level_target"]]
                * self.cfg["rank"]["boss_growth"] ** self.rank)
        return self.power * hero * bonus >= need

    def best_purchase(self, now, hero, rush):
        """Return (value, cost, action), where value is output gained per gold."""
        caps, floors = self.lanes(), self.power * hero
        weakest = 0 if caps[0] <= caps[1] else 1
        level = self.lane[weakest]
        lane_limits = caps[weakest] <= floors * rush
        if lane_limits and level < self.tb.cap:
            to = self.tb.step(level)
            cost = self.cfg["lane"]["cost_share"] * self.cost_sum * (self.tb.spent[to] - self.tb.spent[level])
            gain = caps[weakest] * (self.tb.mult[to] / self.tb.mult[level] - 1)
            return gain / cost, cost, ("lane", weakest, to)
        options = []
        if self.heap:
            value, _, _, _, cost = self.heap[0]
            options.append((-value * hero, cost, ("floor",)))
        i = len(self.levels)
        if i < self.depth:
            cost = self.cfg["floor"]["open_cost_levels"] * self.tb.cost[i]
            if i % 10 == 0 and self.seal_ready is None:
                options.append((5 * self.tb.out[i] * hero / cost, cost, ("seal",)))
            elif i % 10 or now >= self.seal_ready:
                price = 0 if i % 10 == 0 else cost
                options.append((5 * self.tb.out[i] * hero / cost, price, ("open",)))
        return max(options) if options else None

    def apply(self, action, now):
        if action[0] == "lane":
            self.lane[action[1]] = action[2]
        elif action[0] == "floor":
            _, i, to, gain, _ = heapq.heappop(self.heap)
            self.levels[i] = to
            self.power += gain
            self.push(i)
        elif action[0] == "seal":
            block = len(self.levels) // 10 - 1
            self.seal_ready = now + 60 * self.cfg["seal_minutes"][block]
        else:
            self.add_floor()


class Planet:
    def __init__(self, cfg, tb, number, start):
        self.cfg, self.number, self.start = cfg, number, start
        self.dungeons = [Dungeon(cfg, tb, number, i) for i in range(cfg["dungeon"]["per_planet"])]
        self.gold = 10 * self.dungeons[0].c0
        self.last, self.cleared_at, self.peak = start, None, 0.0

    def play(self, game, begin, end):
        cfg, hardness = self.cfg, self.cfg["planet"]["hardness"][self.number]
        now = begin
        away = min(begin - self.last, cfg["offline_cap_hours"] * 3600)
        newest = game.planets[-1] is self
        rates = {}

        def refresh(d):
            hero = game.hero(self.number) if newest and d is top else 1.0
            bonus = cfg["rank"]["income"] ** d.rank * game.renown_bonus()
            rates[d.index] = d.o0 * d.flow(hero) * bonus / hardness
            return hero, bonus

        def choose(d):
            hero, bonus = info[d.index]
            found = d.best_purchase(now, hero, game.rush)
            if not found:
                return None
            value, cost, action = found
            return value * d.o0 / d.c0 * bonus / hardness, cost * d.c0, action, d

        live = [d for d in self.dungeons if d.opened]
        top = live[-1]
        info = {d.index: refresh(d) for d in live}
        self.gold += sum(rates.values()) * away
        picks = {d.index: choose(d) for d in live}
        while True:
            for d in live:  # Seals open on their own timer
                if d.seal_ready is not None and now >= d.seal_ready:
                    d.apply(("open",), now)
                    info[d.index] = refresh(d)
                    picks[d.index] = choose(d)
            for d in live:
                hero, bonus = info[d.index]
                if d.rank < d.ceiling() and d.boss_beaten(bonus, hero):
                    self.finish_run(game, d, now)
                    for other in live:
                        info[other.index] = refresh(other)
                        picks[other.index] = choose(other)
            income = sum(rates.values())
            nxt = next((d for d in self.dungeons if not d.opened), None)
            unlock = nxt and self.dungeons[nxt.index - 1].rank > 0
            price = cfg["dungeon"]["unlock_cost_levels"] * nxt.c0 if unlock else 0
            if unlock and price <= self.gold + income * 3600:
                best = (0, price, None, nxt)
            else:
                best = max((p for p in picks.values() if p), default=None, key=lambda p: p[0])
            timers = [d.seal_ready for d in live if d.seal_ready is not None]
            wake = min(timers + [end])
            if best:
                wait = max(SECONDS_PER_ACTION if newest else 0, (best[1] - self.gold) / income)
            if best and now + wait <= wake:
                _, cost, action, d = best
                now += wait
                self.gold = max(self.gold + income * wait - cost, 0.0)
                self.peak = max(self.peak, cost)
                game.purchases += 1
                if action is None:
                    d.opened = True
                    live, top = live + [d], d
                    for other in live:
                        info[other.index] = refresh(other)
                        picks[other.index] = choose(other)
                else:
                    d.apply(action, now)
                    info[d.index] = refresh(d)
                    picks[d.index] = choose(d)
            else:
                self.gold += income * (wake - now)
                now = wake
                if now >= end:
                    break
        self.last = end

    def finish_run(self, game, d, now):
        cfg, r = self.cfg, self.cfg["renown"]
        capped = sum(level == d.tb.cap for level in d.levels + d.lane) / (len(d.levels) + 2)
        game.renown += (r["per_run"] * r["per_planet_growth"] ** self.number
                        * r["per_rank_growth"] ** d.rank * (1 + capped))
        d.rank += 1
        game.runs.append((self.number, d.index, d.rank, now))
        ranks = [x.rank for x in self.dungeons]
        if min(ranks) >= 1 and self.cleared_at is None:
            self.cleared_at = now
        stage = 2 if min(ranks) >= cfg["depth_100_rank"] else 1 if min(ranks) >= 1 else 0
        for other in self.dungeons:  # a Dungeon waiting at its ceiling deepens in place
            if other is d or other.rank >= other.ceiling():
                other.depth = cfg["depths"][stage]
        d.reset()


class Game:
    def __init__(self, cfg, heroes=1.0, rush=1.0):
        self.cfg, self.heroes, self.rush = cfg, heroes, rush
        self.tb = Tables(cfg)
        self.renown, self.purchases, self.runs, self.day = 0.0, 0, [], 0
        self.planets = [Planet(cfg, self.tb, 0, 18 * 3600.0)]

    def hero(self, planet):
        return 1 + (self.cfg["heroes"]["assumed_bonus"][planet] - 1) * self.heroes

    def renown_bonus(self):
        return 1 + self.renown * self.cfg["renown"]["income_per_point"]

    def play_day(self):
        for hour, minutes in ([(18, 90)] if self.day == 0 else CHECKINS):
            begin = self.day * DAY + hour * 3600
            for planet in list(self.planets):
                planet.play(self, begin, begin + minutes * 60)
        self.day += 1
        # A new Planet opens the next morning, so tune() can set its hardness before anyone plays it.
        if self.planets[-1].cleared_at is not None and len(self.planets) < len(CLEAR_DAYS):
            start = self.day * DAY + CHECKINS[0][0] * 3600
            self.planets.append(Planet(self.cfg, self.tb, len(self.planets), start))

    def play_until_cleared(self, number, limit_days):
        """Return days spent on that Planet, or None when it takes longer than limit_days."""
        while True:
            if len(self.planets) > number:
                p = self.planets[number]
                if p.cleared_at is not None:
                    return (p.cleared_at - p.start) / DAY
                if self.day * DAY - p.start > limit_days * DAY:
                    return None
            self.play_day()


def try_hardness(job):
    game, number, hardness = job
    game.cfg["planet"]["hardness"][number] = hardness
    return game.play_until_cleared(number, CLEAR_DAYS[number] * 1.05)


def tune(cfg):
    """Fit one Planet at a time, trying several values in parallel and narrowing twice."""
    game = Game(cfg)
    game.play_until_cleared(0, 60)
    workers = max(1, min(8, (os.cpu_count() or 2) - 2))
    with multiprocessing.Pool(workers) as pool:
        for number in range(1, len(CLEAR_DAYS)):
            low, high = 0.0, 12.0  # powers of ten
            for _ in range(3):
                points = [low + (high - low) * i / 9 for i in range(1, 9)]
                days = pool.map(try_hardness, [(game, number, 10**x) for x in points], chunksize=1)
                fits = [x for x, d in zip(points, days) if d is not None and d <= CLEAR_DAYS[number]]
                low, high = max(fits, default=low), min([x for x in points if x > max(fits, default=low)], default=high)
            chosen = float(f"{10**low:.3g}")
            cfg["planet"]["hardness"][number] = game.cfg["planet"]["hardness"][number] = chosen
            print(f"Planet {number + 1}: hardness {chosen:g}, {game.play_until_cleared(number, 200)} days", flush=True)
    PATH.write_text(json.dumps(cfg, indent=2) + "\n")


def report(cfg, heroes, rush):
    game, ok = Game(cfg, heroes, rush), True

    def line(name, value, target, unit):
        nonlocal ok
        good = value is not None and abs(value / target - 1) <= TOLERANCE
        ok &= good
        shown = "never" if value is None else f"{value:.1f}"
        print(f"{'ok  ' if good else 'MISS'} {name}: {shown} {unit} (target {target})")

    first = None
    for number, target in enumerate(CLEAR_DAYS):
        took = game.play_until_cleared(number, target * 4)
        if number == 0:
            first = (game.runs[0][3] - 18 * 3600) / 60 if game.runs else None
            line("first Run", first, FIRST_RUN_MINUTES, "min")
        line(f"Planet {number + 1} cleared in", took, target, "days")
        if took is None:
            break
        if number == len(CLEAR_DAYS) - 2:
            line("all Planets open after", game.planets[number].cleared_at / DAY, 180, "days")
    from bignum_format import format_number
    for p in game.planets:
        ends = [t for n, _, rank, t in game.runs if n == p.number and rank == 10]
        done = f"day {max(ends) / DAY:.0f}" if len(ends) == 5 else "not yet"
        print(f"     Planet {p.number + 1}: all five Dungeons at Rank 10: {done}")
    print(f"Runs {len(game.runs)}, purchases {game.purchases}, Renown {game.renown:.0f}")
    print("Ranks", [[d.rank for d in p.dungeons] for p in game.planets])
    print("Largest price", format_number(max(p.peak for p in game.planets)))
    return ok


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tune", action="store_true")
    parser.add_argument("--heroes", type=float, default=1.0)
    parser.add_argument("--rush", type=float, default=1.0)
    args = parser.parse_args()
    config = json.loads(PATH.read_text())
    if args.tune:
        tune(config)
    else:
        sys.exit(0 if report(config, args.heroes, args.rush) else 1)
