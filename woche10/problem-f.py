import sys
import math


def blocking_arc(p, xR, yR, rR, xO, yO, rO):
    dx, dy = xO - xR, yO - yR
    D = math.hypot(dx, dy)
    s = rO + rR
    if s == 0 or s >= D:
        return []
    Ix = (rO * xR + rR * xO) / s
    Iy = (rO * yR + rR * yO) / s
    alpha = math.asin(s / D)
    theta_c = math.atan2(dy, dx)

    def find_phi(target: float) -> float:
        cx, sy = math.cos(target), math.sin(target)
        b = Ix * cx + Iy * sy
        c = Ix * Ix + Iy * Iy - p * p
        disc = b * b - c
        if disc < 0:
            disc = 0.0
        t = -b + math.sqrt(disc)
        return math.atan2(Iy + t * sy, Ix + t * cx) % (2 * math.pi)

    phi_s = find_phi(theta_c - alpha)
    phi_e = find_phi(theta_c + alpha)
    if phi_e >= phi_s:
        return [(phi_s, phi_e)]
    return [(phi_s, 2 * math.pi), (0.0, phi_e)]


def union_measure(arcs: list[tuple[float, float]]) -> float:
    if not arcs:
        return 0.0
    arcs.sort()
    total = 0.0
    cs, ce = arcs[0]
    for s, e in arcs[1:]:
        if s <= ce:
            if e > ce:
                ce = e
        else:
            total += ce - cs
            cs, ce = s, e
    total += ce - cs
    return total


def main() -> None:
    data = sys.stdin.buffer.read().split()
    idx = 0
    t = int(data[idx])
    idx += 1
    out: list[str] = []
    for _ in range(t):
        n = int(data[idx]); idx += 1
        p = int(data[idx]); idx += 1
        xR = int(data[idx]); idx += 1
        yR = int(data[idx]); idx += 1
        rR = int(data[idx]); idx += 1
        arcs: list[tuple[float, float]] = []
        for _ in range(n):
            xO = int(data[idx]); idx += 1
            yO = int(data[idx]); idx += 1
            rO = int(data[idx]); idx += 1
            arcs.extend(blocking_arc(p, xR, yR, rR, xO, yO, rO))
        blocked = union_measure(arcs)
        out.append(f"{(2 * math.pi - blocked) / (2 * math.pi):.10f}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
