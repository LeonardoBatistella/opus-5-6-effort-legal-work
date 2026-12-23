#!/usr/bin/env python3
"""Recomputes the score tables and permutation tests from data/*.csv. Python 3.9+, standard library only."""
import collections, csv, itertools, random, statistics as st
from pathlib import Path

DATA = Path(__file__).parent / "data"
RNG = random.Random(20261222)
rows = lambda name: list(csv.DictReader(open(DATA / name, encoding="utf-8")))


def group(rs, value):
    d = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rs:
        d[r["unit"]][r["arm"]].append(value(r))
    return d


def permutation(d, a, b, draws=200_000):
    """Two-sided test on mean(a) - mean(b), shuffling arm labels within each unit."""
    units = [u for u in d if d[u][a] and d[u][b]]
    na, nb = (sum(len(d[u][x]) for u in units) for x in (a, b))
    options, total = [], 1
    for u in units:
        pool, k = d[u][a] + d[u][b], len(d[u][a])
        options.append([(sum(pool[i] for i in c), sum(pool) - sum(pool[i] for i in c))
                        for c in itertools.combinations(range(len(pool)), k)])
        total *= len(options[-1])
    observed = sum(sum(d[u][a]) for u in units) / na - sum(sum(d[u][b]) for u in units) / nb
    exact = total <= 400_000
    it = itertools.product(*options) if exact else ([RNG.choice(o) for o in options] for _ in range(draws))
    n = hits = 0
    for s in it:
        n += 1
        hits += abs(sum(x for x, _ in s) / na - sum(y for _, y in s) / nb) >= abs(observed) - 1e-9
    return observed, hits / n, len(units), "exact" if exact else "Monte Carlo"


def show(title, d, pairs):
    print(f"\n{title}")
    for a, b in pairs:
        o, p, n, how = permutation(d, a, b)
        print(f"  {a} - {b}: {o:+.2f}, p={p:.3f} ({n} units, {how})")


LEVELS = [("xhigh", "max"), ("high", "max"), ("xhigh", "high")]
draft = rows("drafting.csv")
print("DRAFTING, mean score (1 to 5)")
for arm in ("medium", "high", "xhigh", "max"):
    v = [r for r in draft if r["arm"] == arm]
    print(f"  {arm}: n={len(v)}, Claude {st.mean(float(r['claude_adjusted']) for r in v):.2f}, "
          f"Astra {st.mean(float(r['codex']) for r in v):.2f}")
show("DRAFTING, Claude", group(draft, lambda r: float(r["claude_adjusted"])), LEVELS)
show("DRAFTING, Astra", group([r for r in draft if r["codex"]], lambda r: float(r["codex"])), LEVELS)

review, two = rows("review.csv"), rows("review-two-readings.csv")
print("\nREVIEW, serious points found")
for arm in ("medium", "high", "xhigh", "max"):
    v = [r for r in review if r["arm"] == arm]
    f, t = (sum(int(r[k]) for r in v) for k in ("serious_found", "serious_total"))
    print(f"  one reading, {arm}: {f}/{t} ({100 * f / t:.0f}%)")
for arm in ("high", "xhigh", "max"):
    v = [r for r in two if r["arm"] == arm]
    print(f"  two readings, {arm}: {sum(int(r['serious_found_by_either']) for r in v)}/{sum(int(r['serious_total']) for r in v)}")
show("REVIEW, % found per reading", group(review, lambda r: 100 * int(r["serious_found"]) / int(r["serious_total"])),
     LEVELS + [("max", "medium")])
one = group(review, lambda r: int(r["serious_found"]))
high2 = {r["unit"]: (int(r["serious_found_by_either"]), int(r["serious_total"])) for r in two if r["arm"] == "high"}
units = sorted(high2)
gap = lambda s: 100 * (sum(high2[u][0] for u in s) - sum(st.mean(one[u]["max"]) for u in s)) / sum(high2[u][1] for u in s)
boot = sorted(gap([RNG.choice(units) for _ in units]) for _ in range(20_000))
print(f"\nTwo readings in high minus one in max: {gap(units):+.1f} points, 95% bootstrap {boot[500]:+.1f} to {boot[19499]:+.1f}")

for name, title in (("resume.csv", "RESUME"), ("prepare.csv", "PREPARE"), ("close.csv", "CLOSE")):
    rs = rows(name)
    print(f"\n{title}, items lost")
    for arm in dict.fromkeys(r["arm"] for r in rs):
        v = [r for r in rs if r["arm"] == arm]
        t = sum(int(r["items_total"]) for r in v)
        lost = t - sum(int(r["items_kept"]) for r in v)
        print(f"  {arm}: {lost}/{t} ({100 * lost / t:.0f}%)")
lost = lambda r: int(r["items_total"]) - int(r["items_kept"])
show("RESUME, items lost per answer", group(rows("resume.csv"), lost),
     [("medium", "max"), ("high", "max"), ("xhigh", "max"), ("high", "high+reminder"), ("high+reminder", "max")])
show("CLOSE, items lost per answer", group(rows("close.csv"), lost), LEVELS)
