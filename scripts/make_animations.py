"""Draw the profile animations as SVG.

Usage: python scripts/make_animations.py path/to/scored_test_customers.csv
The dots are the real test-set results: one dot per customer, in file order.
"""
import csv
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "images"
THEMES = {
    "dark": dict(dot="#3d444d", left="#ff7b72", false="#e3b341", text="#f0f6fc", muted="#9198a1",
                 line="#58a6ff", box="#151b23", edge="#3d444d"),
    "light": dict(dot="#c8d1da", left="#cf222e", false="#bf8700", text="#1f2328", muted="#59636e",
                  line="#0969da", box="#f6f8fa", edge="#d1d9e0"),
}
FONT = "font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"


def churn(rows, c):
    cycle, cols, pitch, x0, y0 = 16, 74, 9, 34, 92
    tcols, tpitch, tx0 = 18, 11, 772
    sweep0, sweep1 = 8, 36          # scan, as % of the cycle
    n = {"found": 0, "false": 0, "missed": 0}
    flagged = sorted((i for i, r in enumerate(rows) if r[1]), key=lambda i: -rows[i][0])
    target = {i: k for k, i in enumerate(flagged)}
    still, moving = [], []
    for i, (left, flag) in enumerate(rows):
        col, row = i % cols, i // cols
        x, y = x0 + col * pitch, y0 + row * pitch
        if flag:
            k = target[i]
            dx, dy = tx0 + k % tcols * tpitch - x, y0 + k // tcols * tpitch - y
            kind = "found" if left else "false"
            n[kind] += 1
            moving.append(f'<g class="m f{k // tcols}" style="--x:{dx}px;--y:{dy}px">'
                          f'<circle class="{kind[:2]} c{col}" cx="{x}" cy="{y}" r="3"/></g>')
        elif left:
            n["missed"] += 1
            still.append(f'<circle class="mi c{col}m" cx="{x}" cy="{y}" r="3"/>')
        else:
            still.append(f'<circle cx="{x}" cy="{y}" r="3"/>')
    css, use = [], []
    for col in range(cols):
        p = sweep0 + (sweep1 - sweep0) * col / (cols - 1)
        css.append(f"@keyframes c{col}{{0%,{p:.1f}%,100%{{fill:{c['dot']}}}{p + 1.2:.1f}%,96%{{fill:var(--c)}}}}")
        css.append(f"@keyframes c{col}m{{0%,{p:.1f}%,100%{{fill:{c['dot']};stroke:transparent}}{p + 1.2:.1f}%,96%{{fill:transparent;stroke:var(--c)}}}}")
        use.append(f".c{col}{{animation:c{col} {cycle}s infinite}}.c{col}m{{animation:c{col}m {cycle}s infinite}}")
    for r in range((len(flagged) - 1) // tcols + 1):
        p = 39 + r * 0.45
        css.append(f"@keyframes f{r}{{0%,{p:.2f}%{{transform:none;animation-timing-function:cubic-bezier(.6,0,.2,1)}}"
                   f"{p + 7:.2f}%,94%{{transform:translate(var(--x),var(--y));animation-timing-function:cubic-bezier(.6,0,.2,1)}}"
                   f"99%,100%{{transform:none}}}}")
        use.append(f".f{r}{{animation:f{r} {cycle}s infinite}}")
    end = x0 + (cols - 1) * pitch + 8
    css.append(f"@keyframes scan{{0%,{sweep0 - 1}%{{transform:translateX({x0 - 8}px);opacity:0}}{sweep0}%{{transform:translateX({x0 - 8}px);opacity:1}}"
               f"{sweep1}%{{transform:translateX({end}px);opacity:1}}{sweep1 + 2}%,100%{{transform:translateX({end}px);opacity:0}}}}"
               "@keyframes t1{0%,7%{opacity:1}8.5%,98%{opacity:0}100%{opacity:1}}"
               "@keyframes t2{0%,8.5%{opacity:0}10%,37%{opacity:1}38.5%,100%{opacity:0}}"
               "@keyframes t3{0%,39%{opacity:0}42%,95%{opacity:1}97%,100%{opacity:0}}")
    use.append(f".scan{{animation:scan {cycle}s linear infinite}}.t1{{animation:t1 {cycle}s infinite}}"
               f".t2{{animation:t2 {cycle}s infinite}}.t3{{animation:t3 {cycle}s infinite}}")
    total = f"{len(rows):,}"
    label = (f"Animation of a churn model on {total} test customers. It flags {len(flagged)}: "
             f"{n['found']} who left and {n['false']} false alarms. It misses {n['missed']}.")
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 396" role="img" aria-label="{label}">
<title>{label}</title>
<style>text{{{FONT};fill:{c['text']};font-size:28px;font-weight:600}}.k text{{font-size:22px;font-weight:400}}
circle{{fill:{c['dot']}}}.fo{{--c:{c['left']};fill:var(--c)}}.fa{{--c:{c['false']};fill:var(--c)}}.mi{{--c:{c['left']};fill:transparent;stroke:var(--c);stroke-width:1.8}}
.m{{transform:translate(var(--x),var(--y))}}.t1,.t2,.scan{{opacity:0}}
@media (prefers-reduced-motion:no-preference){{{"".join(css)}{"".join(use)}}}</style>
<text class="t1" x="30" y="50">{total} bank customers. Which ones left?</text>
<text class="t2" x="30" y="50">The model scores every one of them</text>
<text class="t3" x="30" y="50">It found {n['found']} of the {n['found'] + n['missed']} who left</text>
<g>{"".join(still)}</g><g>{"".join(moving)}</g>
<g class="scan"><rect x="-26" y="80" width="26" height="268" fill="{c['line']}" opacity=".14"/><rect x="-1.5" y="80" width="3" height="268" fill="{c['line']}"/></g>
<g class="k t3"><circle class="fo" cx="38" cy="374" r="6"/><text x="52" y="382">{n['found']} found</text>
<circle class="fa" cx="188" cy="374" r="6"/><text x="202" y="382">{n['false']} false alarms</text>
<circle class="mi" cx="384" cy="374" r="6"/><text x="398" y="382">{n['missed']} missed</text></g>
</svg>'''
    return svg, n


def agents(c):
    names = ["Guardrail", "Planner", "Research", "Analysis", "Report", "Evaluation"]
    cycle, w, gap, x0, y = 12, 138, 26, 21, 24
    css, use, boxes = [], [], []
    xs = [x0 + i * (w + gap) for i in range(6)]
    # The good request reaches box i at arrive[i] % of the cycle.
    arrive = [4 + i * 9 for i in range(6)]
    for i, (name, x) in enumerate(zip(names, xs)):
        a = arrive[i]
        extra = "" if i else f"72%{{stroke:{c['edge']}}}74%,82%{{stroke:{c['false']}}}86%{{stroke:{c['edge']}}}"
        css.append(f"@keyframes b{i}{{0%,{a - 1}%{{stroke:{c['edge']}}}{a + 1}%,{a + 7}%{{stroke:{c['line']}}}{a + 11}%{{stroke:{c['edge']}}}{extra}100%{{stroke:{c['edge']}}}}}")
        use.append(f".b{i}{{animation:b{i} {cycle}s infinite}}")
        if i:
            boxes.append(f'<path d="M{x - gap} {y + 29}H{x}" stroke="{c["edge"]}" stroke-width="2"/>')
        boxes.append(f'<rect class="b{i}" x="{x}" y="{y}" width="{w}" height="58" rx="8" fill="{c["box"]}" stroke="{c["edge"]}" stroke-width="2.5"/>'
                     f'<text x="{x + w / 2}" y="{y + 37}" text-anchor="middle">{name}</text>')
    steps = "".join(f"{a}%,{a + 6}%{{transform:translateX({x}px)}}" for a, x in zip(arrive, xs))
    css.append(f"@keyframes good{{0%{{transform:translateX(-20px);opacity:0}}2%{{opacity:1}}{steps}"
               f"58%{{opacity:1}}62%,100%{{transform:translateX({xs[-1] + w}px);opacity:0}}}}")
    css.append(f"@keyframes bad{{0%,69%{{transform:translate(-20px,0);opacity:0}}71%{{opacity:1}}74%,79%{{transform:translate({xs[0]}px,0)}}"
               f"84%,92%{{transform:translate({xs[0]}px,60px);opacity:1}}96%,100%{{transform:translate({xs[0]}px,60px);opacity:0}}}}"
               "@keyframes stop{0%,82%{opacity:0}85%,92%{opacity:1}96%,100%{opacity:0}}")
    use.append(f".good{{animation:good {cycle}s ease-in-out infinite}}.bad{{animation:bad {cycle}s ease-in-out infinite}}.stop{{animation:stop {cycle}s infinite}}")
    label = ("Diagram of the multi-agent app. A request passes the guardrail, then the planner, research, "
             "analysis, report and evaluation steps. An unsafe request stops at the guardrail.")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 132" role="img" aria-label="{label}">
<title>{label}</title>
<style>text{{{FONT};fill:{c['text']};font-size:21px;font-weight:600}}.stop{{fill:{c['muted']};font-weight:400}}.good{{opacity:0}}.bad{{transform:translate({xs[0]}px,60px)}}
@media (prefers-reduced-motion:no-preference){{{"".join(css)}{"".join(use)}}}</style>
{"".join(boxes)}
<circle class="good" cx="{w / 2}" cy="{y}" r="7" fill="{c['line']}"/>
<circle class="bad" cx="0" cy="{y + 29}" r="7" fill="{c['false']}"/>
<text class="stop" x="{xs[0] + 18}" y="{y + 96}">Unsafe requests stop here</text>
</svg>'''


if __name__ == "__main__":
    with open(sys.argv[1], newline="") as f:
        rows = [(int(r["churned"]), int(r["flagged"])) for r in csv.DictReader(f)]
    OUT.mkdir(exist_ok=True)
    for name, colours in THEMES.items():
        svg, counts = churn(rows, colours)
        (OUT / f"churn-{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
        (OUT / f"agents-{name}.svg").write_text(agents(colours), encoding="utf-8", newline="\n")
    print(len(rows), counts)
