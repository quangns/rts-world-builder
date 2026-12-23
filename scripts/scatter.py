"""Seeded cluster placement on a flat square with a central lane."""
import argparse, json, math, random

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--size', type=float, default=64)
    p.add_argument('--road', type=float, default=4)
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--group', action='append', required=True, metavar='ID:COUNT:RADIUS')
    a = p.parse_args()
    if not (0 <= a.road < a.size < math.inf):
        p.error('Require 0 <= road < size')
    points = []
    seen = set()
    for group in a.group:
        try:
            name, count, radius = group.split(':')
            n, r = int(count), float(radius)
        except ValueError:
            p.error('Use ID:COUNT:RADIUS')
        if not name or name in seen or n < 1 or not 0 < r <= (a.size-a.road)/4:
            p.error('Check unique ID, positive count and feasible radius for '+group)
        seen.add(name)
        rng = random.Random(str(a.seed)+'/'+name)
        edge = a.size/2-r
        margin = a.road/2+r
        centers = [(rng.choice([-1,1])*rng.uniform(margin,edge),rng.uniform(-edge,edge))
                   for _ in range(math.ceil(n/6))]
        for i in range(n):
            for trial in range(1000):
                cx, cz = rng.choice(centers)
                x, z = rng.gauss(cx,3*r), rng.gauss(cz,3*r)
                if trial >= 300:
                    x, z = rng.uniform(-edge,edge), rng.uniform(-edge,edge)
                if not (margin <= abs(x) <= edge and abs(z) <= edge):
                    continue
                if any(math.hypot(x-q['x'],z-q['z']) < r+q['radius'] for q in points):
                    continue
                points.append(dict(id=f'{name}_{i}',kind=name,x=x,z=z,radius=r,
                                   yaw_deg=rng.randrange(360),variant=rng.randrange(3)))
                break
            else:
                p.error('Placement failed for '+group+'; enlarge size or reduce density')
    print(json.dumps(dict(seed=a.seed,size=a.size,road=a.road,points=points),indent=2))

if __name__ == '__main__':
    main()
