#!/usr/bin/env python3
"""Draw the charts and illustrations in docs/assets/images. Standard library only.

    python tools/make_figures.py

Charts are written twice, `<name>-light.svg` and `<name>-dark.svg`, and the pages show the one that
fits the reader's colour mode. Illustrations use one file for both modes. Numbers in the charts are
computed here, so change the inputs below instead of editing an SVG by hand.
"""

from __future__ import annotations

import math
from pathlib import Path
from statistics import NormalDist

OUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "images"
SANS = "ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# Chart colours per mode. The three series colours pass colour-vision and contrast checks on both surfaces.
THEMES = {
    "light": {"surface": "#f8fafc", "ink": "#1e293b", "muted": "#475569", "grid": "#e2e8f0", "axis": "#cbd5e1",
              "a": "#4f46e5", "b": "#0d9488", "c": "#d97706", "bad": "#e11d48", "quiet": "#cbd5e1", "box": "#ffffff"},
    "dark": {"surface": "#14151f", "ink": "#e7e9f3", "muted": "#a8adc4", "grid": "#262938", "axis": "#43475f",
             "a": "#818cf8", "b": "#0d9488", "c": "#d97706", "bad": "#f43f5e", "quiet": "#3a3e55", "box": "#1c1e2b"},
}


# ------------------------------------------------------------------ helpers

def text(x, y, value, fill, size=14, weight=400, anchor="start", family=SANS):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}">{value}</text>')


def line(x1, y1, x2, y2, stroke, width=1.0, extra=""):
    return f'<path d="M{x1:g} {y1:g}L{x2:g} {y2:g}" stroke="{stroke}" stroke-width="{width:g}" fill="none" stroke-linecap="round" {extra}/>'


def arrow(x1, y1, x2, y2, stroke, width=2.0, head=7):
    angle = math.atan2(y2 - y1, x2 - x1)
    left = (x2 - head * math.cos(angle - 0.6), y2 - head * math.sin(angle - 0.6))
    right = (x2 - head * math.cos(angle + 0.6), y2 - head * math.sin(angle + 0.6))
    return (line(x1, y1, x2, y2, stroke, width) +
            f'<path d="M{left[0]:.1f} {left[1]:.1f}L{x2:g} {y2:g}L{right[0]:.1f} {right[1]:.1f}" stroke="{stroke}" '
            f'stroke-width="{width:g}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def save(name, width, height, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:g} {height:g}" role="img">\n{body}\n</svg>\n', encoding="utf-8")


def chart(name, width, height, draw):
    for mode, theme in THEMES.items():
        save(f"{name}-{mode}.svg", width, height, draw(theme))


# ------------------------------------------------------------------ charts

def score_threshold(t):
    """Two score distributions and one threshold. The curves are an illustration, not measured data."""
    impostor, genuine, cut = NormalDist(0.05, 0.10), NormalDist(0.50, 0.13), 0.28
    left, right, base, top = 30, 610, 236, 44
    lo, hi, peak = -0.30, 0.92, impostor.pdf(0.05)
    sx = lambda v: left + (v - lo) / (hi - lo) * (right - left)
    sy = lambda p: base - p / peak * (base - top)

    def curve(dist, a, b, steps=90):
        return [(sx(a + (b - a) * i / steps), sy(dist.pdf(a + (b - a) * i / steps))) for i in range(steps + 1)]

    def area(points, fill, opacity):
        path = "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
        return f'<path d="M{points[0][0]:.1f} {base}L{path}L{points[-1][0]:.1f} {base}Z" fill="{fill}" fill-opacity="{opacity}"/>'

    def stroke(points, color):
        return f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in points)}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>'

    out = [area(curve(impostor, lo, cut), t["c"], 0.12), area(curve(genuine, cut, hi), t["a"], 0.12),
           area(curve(impostor, cut, hi), t["c"], 0.75), area(curve(genuine, lo, cut), t["a"], 0.75),
           stroke(curve(impostor, lo, hi), t["c"]), stroke(curve(genuine, lo, hi), t["a"]),
           line(left, base, right, base, t["axis"])]
    x = sx(cut)
    out += [line(x, 26, x, base, t["muted"], 1.5, 'stroke-dasharray="6 4"'), text(x, 18, "Threshold", t["ink"], 14, 600, "middle"),
            text(sx(0.05) - 58, 62, "Different", t["ink"], 14, 600, "end"), text(sx(0.05) - 58, 80, "people", t["ink"], 14, 600, "end"),
            text(sx(0.50) + 62, 96, "Same person", t["ink"], 14, 600),
            line(sx(0.225), base - 7, sx(0.13), base + 26, t["muted"]), text(sx(0.13), base + 42, "Genuine users rejected", t["ink"], 13, 400, "middle"),
            text(sx(0.13), base + 59, "(false non-matches)", t["muted"], 12.5, 400, "middle"),
            line(sx(0.30), base - 5, sx(0.44), base + 26, t["muted"]), text(sx(0.44), base + 42, "Impostors accepted", t["ink"], 13, 400, "middle"),
            text(sx(0.44), base + 59, "(false matches)", t["muted"], 12.5, 400, "middle"),
            text(left, base + 20, "Low score", t["muted"], 12.5), text(right, base + 20, "High score", t["muted"], 12.5, 400, "end")]
    return "\n".join(out)


def false_hits(t):
    """Expected false matches of one search = gallery size x false match rate."""
    left, right, top, base = 74, 470, 24, 262
    xs, ys = [4, 5, 6, 7, 8], [-2, -1, 0, 1, 2, 3, 4]
    sx = lambda v: left + (v - 4) / 4 * (right - left)
    sy = lambda v: base - (v + 2) / 6 * (base - top)
    out = []
    for y in ys:
        out += [line(left, sy(y), right, sy(y), t["grid"]),
                text(left - 10, sy(y) + 4, {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1,000", 4: "10,000"}[y], t["muted"], 13, 400, "end")]
    for x in xs:
        out.append(text(sx(x), base + 22, {4: "10K", 5: "100K", 6: "1M", 7: "10M", 8: "100M"}[x], t["muted"], 13, 400, "middle"))
    out += [line(left, base, right, base, t["axis"]), line(left, sy(0), right, sy(0), t["muted"], 1.5, 'stroke-dasharray="6 4"')]
    for exponent, label in ((4, "1 in 10,000"), (5, "1 in 100,000"), (6, "1 in 1,000,000")):
        out += [line(sx(4), sy(4 - exponent), sx(8), sy(8 - exponent), t["a"], 2),
                f'<circle cx="{sx(8):g}" cy="{sy(8 - exponent):g}" r="5" fill="{t["a"]}" stroke="{t["surface"]}" stroke-width="2"/>',
                text(right + 14, sy(8 - exponent) + 5, f"FMR {label}", t["ink"], 13.5, 600)]
    out += [text(right + 14, sy(0) + 5, "1 false match per search", t["muted"], 13),
            text((left + right) / 2, base + 46, "Faces in the gallery", t["muted"], 13, 400, "middle"),
            text(left - 62, 12, "False matches per search", t["muted"], 13)]
    return "\n".join(out)


def zero_errors(t):
    """Upper 95% limit of the true error rate after n tests without an error: 1 - 0.05^(1/n)."""
    rows = [50, 150, 300, 1000, 3000]
    left, scale, y = 150, 380 / 6, 46
    out = [text(left - 16, 16, "Tests with 0 errors", t["muted"], 13, 400, "end"), text(left, 16, "The true error rate can still be as high as (95% confidence)", t["muted"], 13)]
    for n in rows:
        limit = 100 * (1 - 0.05 ** (1 / n))
        width = max(3, limit * scale)
        out += [text(left - 16, y + 5, f"{n:,}", t["ink"], 14, 600, "end"),
                f'<path d="M{left} {y - 9}H{left + width - min(4, width / 2):.1f}a{min(4, width / 2):.1f} {min(4, width / 2):.1f} 0 0 1 {min(4, width / 2):.1f} {min(4, width / 2):.1f}V{y + 9 - min(4, width / 2):.1f}a{min(4, width / 2):.1f} {min(4, width / 2):.1f} 0 0 1 -{min(4, width / 2):.1f} {min(4, width / 2):.1f}H{left}Z" fill="{t["a"]}"/>',
                text(left + width + 10, y + 5, f"{limit:.1f}%", t["ink"], 14, 600)]
        y += 36
    out.append(line(left, 30, left, y - 20, t["axis"]))
    return "\n".join(out)


def base_rate(t):
    """1,000 applicants, 1% fraud, a check that finds 90% of fraud and flags 3% of genuine people."""
    people, fraud, caught, flagged = 1000, 10, 9, 30
    cols, step, r, x0, y0 = 50, 12.4, 4.2, 8, 10
    out = []
    for i in range(people):
        # Fill column by column, so that the flagged people form one block on the left.
        col, row = divmod(i, people // cols)
        x, y = x0 + col * step, y0 + row * step
        if i < caught:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["bad"]}"/>')
        elif i < caught + flagged:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["c"]}"/>')
        elif i == caught + flagged:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 0.8}" fill="none" stroke="{t["bad"]}" stroke-width="1.8"/>')
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["quiet"]}"/>')
    y = y0 + 20 * step + 20
    share = round(100 * caught / (caught + flagged))
    legend = [(t["bad"], "fill", f"{caught} fraudsters caught"), (t["c"], "fill", f"{flagged} genuine people flagged"),
              (t["bad"], "ring", f"{fraud - caught} fraudster missed"), (t["quiet"], "fill", f"{people - fraud - flagged} passed correctly")]
    x = 8
    for color, kind, label in legend:
        out.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>' if kind == "fill" else
                   f'<circle cx="{x}" cy="{y}" r="4.2" fill="none" stroke="{color}" stroke-width="1.8"/>')
        out.append(text(x + 11, y + 5, label, t["ink"], 13))
        x += 24 + 6.7 * len(label)
    out.append(text(3, y + 34, f"{caught + flagged} alerts, and only {share}% of them are fraud.", t["ink"], 14.5, 600))
    return "\n".join(out)


def attack_map(t):
    """Where presentation and injection attacks enter the capture path."""
    out = []
    boxes = [(8, "Face or", "document"), (182, "Camera", ""), (330, "App or", "browser"), (478, "Server", "")]
    y, h = 104, 62
    for x, first, second in boxes:
        w = 112
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{t["box"]}" stroke="{t["axis"]}" stroke-width="1.5"/>')
        if second:
            out += [text(x + w / 2, y + 28, first, t["ink"], 14.5, 600, "middle"), text(x + w / 2, y + 47, second, t["ink"], 14.5, 600, "middle")]
        else:
            out.append(text(x + w / 2, y + 37, first, t["ink"], 14.5, 600, "middle"))
    out += [arrow(124, y + 31, 176, y + 31, t["muted"]), arrow(298, y + 31, 324, y + 31, t["muted"]), arrow(446, y + 31, 472, y + 31, t["muted"])]
    # Presentation attack: in front of the camera.
    out += [arrow(150, 62, 150, y + 20, t["c"], 2.5, 8), text(150, 26, "Presentation attack", t["ink"], 14.5, 600, "middle"),
            text(150, 46, "print, screen or mask", t["muted"], 13, 400, "middle")]
    # Injection attack: behind the camera.
    out += [arrow(311, 62, 311, y + 20, t["bad"], 2.5, 8), arrow(459, 62, 459, y + 20, t["bad"], 2.5, 8), line(311, 62, 459, 62, t["bad"], 2.5),
            text(385, 26, "Injection attack", t["ink"], 14.5, 600, "middle"), text(385, 46, "fake video replaces the camera feed", t["muted"], 13, 400, "middle")]
    out += [line(8, 200, 294, 200, t["c"], 3), text(8, 222, "Found by liveness detection (PAD)", t["ink"], 13.5),
            line(311, 200, 590, 200, t["bad"], 3), text(311, 222, "Found by capture integrity checks (IAD)", t["ink"], 13.5)]
    return "\n".join(out)


def document_sizes(t):
    """ID-1, ID-2 and ID-3 drawn to scale, with the number of MRZ lines and characters."""
    formats = [("TD1", "most ID cards", 85.6, 54.0, 3, 30), ("TD2", "older ID cards, some visas", 105.0, 74.0, 2, 36), ("TD3", "passport page", 125.0, 88.0, 2, 44)]
    scale, x, base = 1.72, 2, 168
    out = []
    for code, use, w_mm, h_mm, rows, chars in formats:
        w, h = w_mm * scale, h_mm * scale
        top = base - h
        out += [f'<rect x="{x:.1f}" y="{top:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{t["box"]}" stroke="{t["a"]}" stroke-width="2"/>']
        for r in range(rows):
            out.append(f'<path d="M{x + 9:.1f} {base - 11 - (rows - 1 - r) * 9:.1f}H{x + w - 9:.1f}" stroke="{t["muted"]}" stroke-width="4" stroke-dasharray="2.2 1.6"/>')
        if code == "TD1":
            out.append(text(x + w / 2, top + 30, "MRZ on the back", t["muted"], 12.5, 400, "middle"))
        out += [text(x, base + 24, f"{code} · {w_mm:g} × {h_mm:g} mm", t["ink"], 14, 600), text(x, base + 43, use, t["muted"], 13),
                text(x, base + 61, f"MRZ: {rows} × {chars} characters", t["muted"], 13)]
        x += w + 34
    return "\n".join(out)


def face_angle(t):
    """Cosine similarity is the cosine of the angle between two embeddings."""
    out = []
    for x0, title, cosine, color, note in ((40, "Same person", 0.60, t["b"], "small angle, high score"), (345, "Different people", 0.05, t["c"], "wide angle, score near 0")):
        ox, oy, r = x0 + 6, 206, 150
        a1, a2 = math.radians(4), math.radians(4) + math.acos(cosine)
        p1, p2 = (ox + r * math.cos(a1), oy - r * math.sin(a1)), (ox + r * math.cos(a2), oy - r * math.sin(a2))
        q1, q2 = (ox + 46 * math.cos(a1), oy - 46 * math.sin(a1)), (ox + 46 * math.cos(a2), oy - 46 * math.sin(a2))
        out += [f'<path d="M{ox} {oy}L{q1[0]:.1f} {q1[1]:.1f}A46 46 0 0 0 {q2[0]:.1f} {q2[1]:.1f}Z" fill="{color}" fill-opacity="0.2"/>',
                arrow(ox, oy, p1[0], p1[1], t["a"], 2.5, 9), arrow(ox, oy, p2[0], p2[1], color, 2.5, 9),
                text(p1[0] + 10, p1[1] + 5, "ID photo", t["ink"], 13.5), text(p2[0] + 10, p2[1] + 5, "Selfie", t["ink"], 13.5),
                text(x0, 22, title, t["ink"], 15, 600), text(x0 + 100, 116 if cosine > 0.3 else 128, f"{math.degrees(math.acos(cosine)):.0f}°  →  cosine {cosine:.2f}", t["ink"], 14, 600),
                text(x0, 236, note, t["muted"], 13)]
    return "\n".join(out)


def bar(x, y, width, height, fill):
    """Horizontal bar with a square start and a rounded end."""
    r = min(4, width / 2)
    return f'<path d="M{x:g} {y:g}h{width - r:.1f}a{r:g} {r:g} 0 0 1 {r:g} {r:g}v{height - 2 * r:g}a{r:g} {r:g} 0 0 1 -{r:g} {r:g}h-{width - r:.1f}z" fill="{fill}"/>'


def waiting_time(t):
    """Steps of one check on a time axis. Invented times. A step starts when the steps it needs are done."""
    steps = [("Upload", 1.2, []), ("Read the document", 0.8, ["Upload"]), ("Forgery checks", 1.1, ["Upload"]), ("Liveness", 0.6, ["Upload"]),
             ("Face match", 0.3, ["Read the document"]), ("Watchlists", 0.5, ["Read the document"]), ("Official register", 1.8, ["Read the document"]),
             ("Decision", 0.1, ["Forgery checks", "Liveness", "Face match", "Watchlists", "Official register"])]
    start, end, needs = {}, {}, {}
    for name, seconds, before in steps:
        start[name] = max((end[b] for b in before), default=0.0)
        end[name], needs[name] = start[name] + seconds, before
    critical, step = {"Decision"}, "Decision"
    while needs[step]:
        step = max(needs[step], key=end.get)
        critical.add(step)
    left, top, row, scale = 150, 44, 29, 440 / 4
    out = []
    for s in range(5):
        x = left + s * scale
        out += [line(x, top - 14, x, top + row * len(steps) - 6, t["grid"]), text(x, top - 22, f"{s} s", t["muted"], 13, 400, "middle")]
    for i, (name, seconds, _) in enumerate(steps):
        y, on = top + i * row, name in critical
        width = max(5, seconds * scale)
        out += [text(left - 14, y + 13, name, t["ink"], 13.5, 600 if on else 400, "end"),
                bar(left + start[name] * scale, y, width, 17, t["a"] if on else t["quiet"]),
                text(left + start[name] * scale + width + 8, y + 13, f"{seconds:.1f}", t["ink"] if on else t["muted"], 13, 600 if on else 400)]
    y = top + row * len(steps) + 16
    out += [f'<rect x="{left}" y="{y - 10}" width="12" height="12" rx="3" fill="{t["a"]}"/>', text(left + 19, y, f"decides the waiting time: {end['Decision']:.1f} seconds", t["ink"], 13.5),
            f'<rect x="{left}" y="{y + 12}" width="12" height="12" rx="3" fill="{t["quiet"]}"/>',
            text(left + 19, y + 22, f"runs at the same time (one after another: {sum(s[1] for s in steps):.1f} seconds)", t["ink"], 13.5)]
    return "\n".join(out)


# Cost of one check in the examples on the cost and unit economics pages. Invented values.
COST = [("Data sources", 0.35), ("Fixed costs", 0.20), ("Manual review", 0.12), ("Storage, messages", 0.03), ("Computing", 0.02)]


def cost_per_check(t):
    left, scale, y = 150, 400 / COST[0][1], 14
    out = [line(left, 6, left, 14 + 34 * len(COST) - 6, t["axis"])]
    for name, value in COST:
        out += [text(left - 14, y + 14, name, t["ink"], 14, 400, "end"), bar(left, y, value * scale, 18, t["a"]),
                text(left + value * scale + 10, y + 14, f"{value:.2f}", t["ink"], 14, 600)]
        y += 34
    out.append(text(left, y + 14, f"Total {sum(v for _, v in COST):.2f} per check", t["ink"], 14, 600))
    return "\n".join(out)


def cost_by_volume(t, price=1.10, monthly_fixed=20_000):
    """Cost of one check at different volumes: variable costs stay, fixed costs are shared by more checks."""
    variable = sum(v for name, v in COST if name != "Fixed costs")
    volumes = [20_000, 50_000, 100_000, 500_000]
    left, scale, top = 134, 424 / 1.6, 52
    out = []
    for i, n in enumerate(volumes):
        y, fixed = top + i * 38, monthly_fixed / n
        w1, w2 = variable * scale, fixed * scale
        out += [text(left - 14, y + 15, f"{n:,}", t["ink"], 14, 600, "end"),
                f'<path d="M{left} {y}h{w1 - 1:.1f}v20h-{w1 - 1:.1f}z" fill="{t["b"]}"/>', bar(left + w1 + 1, y, w2 - 1, 20, t["a"]),
                text(left + w1 + w2 + 10, y + 15, f"{variable + fixed:.2f}", t["ink"], 14, 600)]
    x, bottom = left + price * scale, top + 38 * len(volumes) - 8
    out += [line(left, top - 8, left, bottom, t["axis"]), line(x, top - 14, x, bottom, t["bad"], 2, 'stroke-dasharray="6 5"'),
            text(x, top - 22, f"Price {price:.2f}", t["ink"], 13.5, 600, "middle"), text(left - 14, top - 22, "Checks per month", t["muted"], 13, 400, "end")]
    y = bottom + 26
    for x, color, label in ((left, t["b"], f"Cost of each check: {variable:.2f}"), (left + 190, t["a"], f"Share of the fixed {monthly_fixed:,} per month")):
        out += [f'<rect x="{x}" y="{y - 11}" width="12" height="12" rx="3" fill="{color}"/>', text(x + 19, y, label, t["ink"], 13.5)]
    return "\n".join(out)


# ------------------------------------------------------------------ illustrations

BG = ('<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe6fb"/><stop offset="1" stop-color="#eef2fb"/></linearGradient>')


def person(x, y, scale, shirt="#4f46e5", collar="#4338ca", skin="#f2c6a6", shade="#e2aa86", hair="#2f3452"):
    """The person used in the illustrations of the sister documentation sites."""
    return (f'<g transform="translate({x:g} {y:g}) scale({scale:g})"><path d="M-70 132C-70 82 -44 64 0 64S70 82 70 132V190H-70Z" fill="{shirt}"/>'
            f'<path d="M-16 64L0 82L16 64Z" fill="{collar}"/><rect x="-11" y="26" width="22" height="42" rx="8" fill="{shade}"/>'
            f'<ellipse cx="-30" cy="2" rx="6" ry="9" fill="{shade}"/><ellipse cx="30" cy="2" rx="6" ry="9" fill="{shade}"/><ellipse rx="30" ry="37" fill="{skin}"/>'
            f'<path d="M-31 -4C-34 -40 -14 -47 0 -46C17 -47 35 -38 31 -4C27 -19 16 -27 0 -27C-14 -27 -26 -19 -31 -4Z" fill="{hair}"/>'
            f'<path d="M-17 -13q6 -3.5 11 0M6 -13q6 -3.5 11 0" stroke="{hair}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
            f'<circle cx="-11" cy="-3" r="3.1" fill="#1e1b4b"/><circle cx="11" cy="-3" r="3.1" fill="#1e1b4b"/>'
            f'<path d="M0 2l-3 9h6" stroke="{shade}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-8 19q8 6 16 0" stroke="#9f4b45" stroke-width="2.6" fill="none" stroke-linecap="round"/></g>')


def card(clip, date="M57 44h38", photo=None, date_color="#94a3b8"):
    """A made-up ID card, 150 x 95, with its top left corner at 0,0."""
    face = photo or person(28, 47, 0.40)
    return (f'<defs><clipPath id="{clip}"><rect x="9" y="27" width="38" height="46" rx="4"/></clipPath></defs>'
            '<rect width="150" height="95" rx="9" fill="#ffffff" stroke="#a5b4fc" stroke-width="1.6"/>'
            '<path d="M0 19V9a9 9 0 0 1 9-9h132a9 9 0 0 1 9 9v10Z" fill="#4f46e5"/><path d="M10 10h52" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".85"/>'
            '<circle cx="137" cy="9.500" r="4.500" fill="#ffffff" opacity=".85"/>'
            f'<g clip-path="url(#{clip})"><rect x="9" y="27" width="38" height="46" fill="#dbe4fb"/>{face}</g>'
            '<path d="M57 32h62" stroke="#334155" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="{date}" stroke="{date_color}" stroke-width="4" stroke-linecap="round"/><path d="M57 56h54M57 68h30" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M10 84h130" stroke="#64748b" stroke-width="4" stroke-dasharray="2.400 1.800"/>')


def tile(name, body, width=200, height=140, defs=""):
    save(name, width, height, f'<defs>{BG}<clipPath id="tile"><rect width="{width}" height="{height}" rx="14"/></clipPath>{defs}</defs>'
         f'<g clip-path="url(#tile)"><rect width="{width}" height="{height}" fill="url(#bg)"/>{body}</g>')


def frame(color, x=17, y=15, w=166, h=110, dash=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{color}" stroke-width="3" {dash}/>'


def documents():
    good, bad = "#10b981", "#f43f5e"
    at = lambda inner, x=25, y=22, rotate=0, scale=1.0: f'<g transform="translate({x} {y}) rotate({rotate} 75 47) scale({scale})">{inner}</g>'
    tile("doc-good.svg", at(card("p")) + frame(good))
    tile("doc-glare.svg", at(card("p")) + '<ellipse cx="118" cy="72" rx="52" ry="30" fill="url(#glare)" transform="rotate(-24 118 72)"/>' + frame(bad),
         defs='<radialGradient id="glare"><stop offset="0" stop-color="#fffbe0"/><stop offset=".5" stop-color="#fef3c0"/><stop offset="1" stop-color="#fde68a" stop-opacity="0"/></radialGradient>')
    tile("doc-cut.svg", at(card("p"), 72, 44, 0, 1.18) + frame(bad, dash='stroke-dasharray="8 7"'))
    tile("doc-blur.svg", f'<g filter="url(#soft)">{at(card("p"))}</g>' + frame(bad), defs='<filter id="soft" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="3.2"/></filter>')
    other = person(28, 47, 0.40, "#d97706", "#b45309", "#eec0a0", "#d9a07c", "#8a4b2a")
    tile("doc-photo-swap.svg", at(card("p", photo=other)) + f'<rect x="30" y="45" width="46" height="54" rx="6" fill="none" stroke="{bad}" stroke-width="3" stroke-dasharray="6 5"/>')
    tile("doc-text-edit.svg", at(card("p", date="M57 44h46", date_color="#1e1b4b")) + f'<rect x="75" y="57" width="62" height="20" rx="6" fill="none" stroke="{bad}" stroke-width="3" stroke-dasharray="6 5"/>')
    moire = "".join(f'<path d="M{x} 0C{x + 16} 45 {x - 12} 95 {x + 10} 140" stroke="#4f46e5" stroke-width="1.6" opacity=".20" fill="none"/>' for x in range(20, 186, 7))
    tile("doc-screen.svg", '<rect x="12" y="8" width="176" height="112" rx="9" fill="#1e1b4b"/><rect x="18" y="14" width="164" height="100" rx="4" fill="#c7d2fe"/>'
         + at(card("p"), 35, 19, 0, 0.86) + f'<g clip-path="url(#screen)">{moire}</g><path d="M78 120h44l6 12H72Z" fill="#312e81"/>',
         defs='<clipPath id="screen"><rect x="18" y="14" width="164" height="100" rx="4"/></clipPath>')
    tile("doc-print.svg", '<g transform="rotate(-3 100 70)"><path d="M14 6H172L188 22V138H14Z" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/><path d="M172 6v16h16Z" fill="#e2e8f0"/>'
         + f'<g filter="url(#grey)">{at(card("p"), 28, 26, 0, 0.92)}</g></g>', defs='<filter id="grey"><feColorMatrix type="saturate" values="0.12"/></filter>')


def attacks():
    corners = ('<g fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".9"><path d="M18 44V26a8 8 0 0 1 8-8h18M156 18h18a8 8 0 0 1 8 8v18M182 196v18a8 8 0 0 1-8 8h-18M44 222H26a8 8 0 0 1-8-8v-18"/></g>')
    floor = '<rect y="190" width="200" height="50" fill="#d7def3"/>'
    mask = ('<g transform="translate(100 104)"><path d="M-33 -30C-20 -40 20 -40 33 -30C36 2 26 34 0 40C-26 34 -36 2 -33 -30Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2.4"/>'
            '<ellipse cx="-12" cy="-6" rx="7" ry="4.600" fill="#1e1b4b"/><ellipse cx="12" cy="-6" rx="7" ry="4.600" fill="#1e1b4b"/><path d="M0 0l-4 12h8M-9 23q9 4 18 0" stroke="#64748b" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M-33 -12L-44 -16M33 -12L44 -16" stroke="#64748b" stroke-width="3" stroke-linecap="round"/></g>')
    tile("present-mask.svg", floor + person(100, 104, 1.0, "#0f766e", "#115e59") + mask + corners, 200, 240)
    window = ('<rect x="22" y="40" width="156" height="112" rx="10" fill="#ffffff" stroke="#a5b4fc" stroke-width="2"/><path d="M22 58h156" stroke="#c7d2fe" stroke-width="2"/>'
              '<g fill="#c7d2fe"><circle cx="34" cy="49" r="3"/><circle cx="44" cy="49" r="3"/><circle cx="54" cy="49" r="3"/></g>'
              '<rect x="66" y="66" width="68" height="78" rx="6" fill="#dbe4fb"/><defs><clipPath id="w"><rect x="66" y="66" width="68" height="78" rx="6"/></clipPath></defs>'
              f'<g clip-path="url(#w)">{person(100, 100, 0.60)}</g>')
    tile("inject-virtual.svg", floor + window + '<path d="M100 158v26m-9-9l9 9 9-9" stroke="#f43f5e" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<rect x="52" y="192" width="96" height="30" rx="15" fill="#1e1b4b"/><text x="100" y="212" font-family="' + SANS + '" font-size="13" font-weight="600" fill="#ffffff" text-anchor="middle">app input</text>', 200, 240)


def hero():
    selfie = ('<g transform="translate(262 24)"><rect width="128" height="196" rx="20" fill="#1e1b4b"/><rect x="8" y="10" width="112" height="176" rx="13" fill="url(#bg)"/>'
              '<clipPath id="s"><rect x="8" y="10" width="112" height="176" rx="13"/></clipPath><g clip-path="url(#s)"><rect x="8" y="146" width="112" height="40" fill="#d7def3"/>'
              f'{person(64, 92, 0.66)}</g><ellipse cx="64" cy="92" rx="38" ry="46" fill="none" stroke="#14b8a6" stroke-width="3"/><rect x="50" y="2.500" width="28" height="4" rx="2" fill="#4338ca"/></g>')
    dots = 'stroke="#14b8a6" stroke-width="4" stroke-dasharray="1 10" stroke-linecap="round" fill="none"'
    pill = ('<rect x="112" y="258" width="212" height="52" rx="26" fill="#d1fae5" stroke="#10b981" stroke-width="2"/><circle cx="141" cy="284" r="14" fill="#10b981"/>'
            '<path d="M133.500 284l5.500 5.500 9.500-10.500" fill="none" stroke="#ffffff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="166" y="291" font-family="{SANS}" font-size="19" font-weight="700" fill="#065f46">Identity verified</text>')
    save("hero.svg", 436, 332, f'<defs>{BG}</defs><g transform="translate(16 52) rotate(-4 90 60) scale(1.38)">{card("p")}</g>{selfie}'
         f'<path d="M116 196v52" {dots}/><path d="M326 228v22" {dots}/>{pill}')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    chart("score-threshold", 640, 304, score_threshold)
    chart("false-hits", 640, 316, false_hits)
    chart("zero-errors", 600, 222, zero_errors)
    chart("base-rate", 640, 320, base_rate)
    chart("attack-map", 600, 234, attack_map)
    chart("document-sizes", 620, 236, document_sizes)
    chart("face-angle", 620, 246, face_angle)
    chart("waiting-time", 640, 324, waiting_time)
    chart("cost-per-check", 620, 206, cost_per_check)
    chart("cost-by-volume", 620, 234, cost_by_volume)
    documents()
    attacks()
    hero()


if __name__ == "__main__":
    main()
