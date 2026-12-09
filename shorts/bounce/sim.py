"""Deterministic physics: ball under gravity inside a circle, elastic bounces, radius grows each bounce."""
import math
CXY = (540.0, 880.0); R = 420.0; G = 2200.0; FPS = 30; SUB = 40
def run(dr, r0=16.0, rmax_frac=0.985, tmax=90.0, stop=True):
    x, y = CXY[0] - 120.0, CXY[1] - 150.0; vx, vy = 420.0, 0.0; r = r0
    frames, bounces = [], []; dt = 1.0 / FPS / SUB; t = 0.0
    while t < tmax:
        frames.append((x, y, r))
        if stop and r >= R * rmax_frac: break
        for _ in range(SUB):
            vy += G * dt; x += vx * dt; y += vy * dt; t += dt
            dx, dy = x - CXY[0], y - CXY[1]; d = math.hypot(dx, dy)
            if d + r >= R:
                nx, ny = dx / d, dy / d; vn = vx * nx + vy * ny
                if vn > 0:
                    vx -= 2 * vn * nx; vy -= 2 * vn * ny
                    # keep it lively: small tangential kick, preserve speed
                    sp = math.hypot(vx, vy); vx += -ny * 18; vy += nx * 18; s2 = math.hypot(vx, vy); vx *= sp / s2; vy *= sp / s2
                    bounces.append((t, x + nx * r, y + ny * r, len(bounces)))
                    r = min(R * rmax_frac, r + dr)
                d2 = R - r - 0.01; x, y = CXY[0] + nx * d2, CXY[1] + ny * d2
    return frames, bounces
if __name__ == '__main__':
    for dr in [2.0, 2.5, 3.0, 3.5, 4.0]:
        f, b = run(dr); print(dr, round(len(f) / FPS, 1), 's', len(b), 'bounces')
