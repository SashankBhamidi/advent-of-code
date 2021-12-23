import heapq

with open("input.txt") as f:
    lines = f.read().splitlines()

COST = {"A": 1, "B": 10, "C": 100, "D": 1000}
DOORS = [2, 4, 6, 8]           # hallway spots right above each room
STOPS = [0, 1, 3, 5, 7, 9, 10]  # where amphipods are allowed to wait


def solve(rows):
    rooms = tuple(tuple(row[i] for row in rows) for i in range(4))
    depth = len(rows)
    goal = tuple(tuple("ABCD"[i] * depth) for i in range(4))
    start = ("." * 11, rooms)
    best = {start: 0}
    heap = [(0, start)]
    while heap:
        cost, (hall, rooms) = heapq.heappop(heap)
        if rooms == goal:
            return cost
        if cost > best[(hall, rooms)]:
            continue
        moves = []
        # hallway -> own room
        for h, a in enumerate(hall):
            if a == ".":
                continue
            r = "ABCD".index(a)
            room = rooms[r]
            if any(x not in (".", a) for x in room):
                continue
            door = DOORS[r]
            if h < door:
                path = hall[h + 1:door + 1]
            else:
                path = hall[door:h]
            if any(x != "." for x in path):
                continue
            slot = max(i for i, x in enumerate(room) if x == ".")
            steps = abs(h - door) + slot + 1
            new_room = room[:slot] + (a,) + room[slot + 1:]
            new_rooms = rooms[:r] + (new_room,) + rooms[r + 1:]
            moves.append((steps * COST[a], hall[:h] + "." + hall[h + 1:], new_rooms))
        # room -> hallway
        for r, room in enumerate(rooms):
            if all(x in (".", "ABCD"[r]) for x in room):
                continue
            slot = next(i for i, x in enumerate(room) if x != ".")
            a = room[slot]
            door = DOORS[r]
            for h in STOPS:
                lo, hi = min(h, door), max(h, door)
                if any(x != "." for x in hall[lo:hi + 1]):
                    continue
                steps = abs(h - door) + slot + 1
                new_room = room[:slot] + (".",) + room[slot + 1:]
                new_rooms = rooms[:r] + (new_room,) + rooms[r + 1:]
                moves.append((steps * COST[a], hall[:h] + a + hall[h + 1:], new_rooms))
        for extra, new_hall, new_rooms in moves:
            state = (new_hall, new_rooms)
            if cost + extra < best.get(state, float("inf")):
                best[state] = cost + extra
                heapq.heappush(heap, (cost + extra, state))


top = [c for c in lines[2] if c in "ABCD"]
bottom = [c for c in lines[3] if c in "ABCD"]
print("Part 1:", solve([top, bottom]))
print("Part 2:", solve([top, list("DCBA"), list("DBAC"), bottom]))
