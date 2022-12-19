import re
from math import prod

blueprints = [list(map(int, re.findall(r"\d+", line))) for line in open("input.txt").read().splitlines()]


def max_geodes(bp, time):
    _, ore_ore, clay_ore, obs_ore, obs_clay, geo_ore, geo_obs = bp
    max_ore = max(ore_ore, clay_ore, obs_ore, geo_ore)
    best = 0

    # robots: r1 ore r2 clay r3 obsidian, stock: s1 s2 s3, geodes counted when a geode bot is built
    def dfs(t, r1, r2, r3, s1, s2, s3, geodes):
        nonlocal best
        best = max(best, geodes)
        if t <= 1:
            return
        # even building a geode bot every minute can't beat best
        if geodes + t * (t - 1) // 2 <= best:
            return
        # jump straight to the next robot we choose to build
        options = []
        if r3:
            options.append(("geo", geo_ore, 0, geo_obs))
        if r2 and r3 < geo_obs:
            options.append(("obs", obs_ore, obs_clay, 0))
        if r2 < obs_clay:
            options.append(("clay", clay_ore, 0, 0))
        if r1 < max_ore:
            options.append(("ore", ore_ore, 0, 0))
        for kind, c1, c2, c3 in options:
            wait = 0
            while (s1 + r1 * wait < c1 or s2 + r2 * wait < c2 or s3 + r3 * wait < c3):
                wait += 1
            if t - wait - 1 <= 0:
                continue
            nt = t - wait - 1
            n1 = s1 + r1 * (wait + 1) - c1
            n2 = s2 + r2 * (wait + 1) - c2
            n3 = s3 + r3 * (wait + 1) - c3
            if kind == "geo":
                dfs(nt, r1, r2, r3, n1, n2, n3, geodes + nt)
            elif kind == "obs":
                dfs(nt, r1, r2, r3 + 1, n1, n2, n3, geodes)
            elif kind == "clay":
                dfs(nt, r1, r2 + 1, r3, n1, n2, n3, geodes)
            else:
                dfs(nt, r1 + 1, r2, r3, n1, n2, n3, geodes)

    dfs(time, 1, 0, 0, 0, 0, 0, 0)
    return best


print("Part 1:", sum(bp[0] * max_geodes(bp, 24) for bp in blueprints))
print("Part 2:", prod(max_geodes(bp, 32) for bp in blueprints[:3]))
