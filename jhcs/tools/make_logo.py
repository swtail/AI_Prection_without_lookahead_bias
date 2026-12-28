#!/usr/bin/env python3
"""Generate the JHCS seal: assets/logo.svg (self-contained) and assets/logo.png (1600 px, transparent)."""
import base64, math, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "assets"
B, G, W = "#16284A", "#B08D3E", "#FFFFFF"
C = 800
b64 = lambda w: base64.b64encode((A / f"fonts/cinzel-latin-{w}-normal.woff2").read_bytes()).decode()
o = []
add = o.append
def pol(r, deg):  # 0 = top, clockwise
    t = math.radians(deg); return C + r*math.sin(t), C - r*math.cos(t)
def circ(r, fill="none", stroke="none", sw=0): add(f'<circle cx="{C}" cy="{C}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def star(x, y, r):
    p = []
    for i in range(10):
        q = r if i % 2 == 0 else r*.42; t = math.pi*i/5
        p.append(f"{x+q*math.sin(t):.1f},{y-q*math.cos(t):.1f}")
    add(f'<polygon points="{" ".join(p)}" fill="{G}"/>')

# ring
circ(795, B); circ(772, "none", G, 7); circ(757, "none", G, 2.5)
circ(566, W, G, 10); circ(548, "none", B, 3)
# ring text
rt, rb = 626, 696
add(f'<path id="t" fill="none" d="M {C-rt},{C} A {rt},{rt} 0 0 1 {C+rt},{C}"/><path id="b" fill="none" d="M {C-rb},{C} A {rb},{rb} 0 0 0 {C+rb},{C}"/>')
for i, s, ls in (("t", "JOURNAL OF HIGH SCHOOL", 9), ("b", "COMPUTER SCIENCE", 13)):
    add(f'<text font-family="Cz" font-weight="700" font-size="100" letter-spacing="{ls}" fill="{W}" text-anchor="middle"><textPath href="#{i}" startOffset="50%">{s}</textPath></text>')
star(*pol(661, 90), 36); star(*pol(661, 270), 36)

# laurel branches: stem along r=478, leaves in pairs
def leaf(x, y, ang, L, w):
    add(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f})"><path d="M0,0 C{L*.25},{-w} {L*.7},{-w} {L},0 C{L*.7},{w} {L*.25},{w} 0,0Z" fill="{G}"/><path d="M{L*.12},0 L{L*.8},0" stroke="{W}" stroke-width="2.5"/></g>')
R = 482
for side in (1, -1):
    x0, y0 = pol(R, 180 - side*3); x1, y1 = pol(R, 180 - side*128)
    add(f'<path d="M{x0:.1f},{y0:.1f} A{R},{R} 0 0 {0 if side==1 else 1} {x1:.1f},{y1:.1f}" fill="none" stroke="{G}" stroke-width="6" stroke-linecap="round"/>')
    n = 15
    for k in range(n):
        a = 11 + k*(117/n); d = 180 - side*a; x, y = pol(R, d)
        # direction of growth (tangent), in SVG degrees
        t = math.degrees(math.atan2(-math.cos(math.radians(a)) * 0 - math.sin(math.radians(a)), side*math.cos(math.radians(a))))
        s = 1 - .25*k/n
        for sp in (33, -33): leaf(x, y, t + sp, 72*s, 15*s)
    t = math.degrees(math.atan2(-math.sin(math.radians(128)), side*math.cos(math.radians(128))))
    leaf(x1, y1, t, 58, 12)

# circuit traces rising from the open pages (mirrored)
def trace(pts, node):
    for m in (1, -1):
        q = [(C + m*x, y) for x, y in pts]
        add('<polyline points="' + " ".join(f"{x},{y}" for x, y in q) + f'" fill="none" stroke="{B}" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>')
        x, y = q[-1]
        add(f'<circle cx="{x}" cy="{y}" r="{17 if node else 14}" fill="{G if node else W}" stroke="{B}" stroke-width="8"/>')
trace([(30, 720), (30, 372)], 1)
trace([(75, 712), (75, 520), (112, 483), (112, 412)], 0)
trace([(120, 706), (120, 580), (190, 510), (190, 448)], 1)
trace([(165, 704), (165, 630), (225, 570), (268, 570)], 0)
trace([(210, 706), (210, 678), (248, 640), (312, 640)], 1)

# open book
for m in (1, -1):
    X = lambda x: C + m*x
    add(f'<path d="M{C},908 C{X(90)},858 {X(210)},852 {X(312)},880 L{X(312)},728 L{X(290)},722 L{X(290)},850 L{C},880Z" fill="{B}"/>')          # cover
    add(f'<path d="M{C},880 C{X(80)},828 {X(200)},822 {X(290)},848 L{X(290)},704 C{X(200)},678 {X(80)},684 {C},736Z" fill="{W}" stroke="{B}" stroke-width="9" stroke-linejoin="round"/>')
    # traces continue on the page and fade into lines of text
    for x, y in ((75, 708), (120, 696), (165, 690), (210, 690)):
        add(f'<path d="M{X(x)},{y-12} L{X(x)},{y+38}" stroke="{B}" stroke-width="11" stroke-linecap="round"/>')
    for k in range(3):
        y = 768 + k*28
        add(f'<path d="M{X(30)},{y+16} C{X(100)},{y-18} {X(190)},{y-22} {X(262)},{y-6}" fill="none" stroke="{G}" stroke-width="7" stroke-linecap="round"/>')
add(f'<path d="M{C},736 L{C},900" stroke="{B}" stroke-width="10" stroke-linecap="round"/>')

add(f'<text x="{C}" y="1028" font-family="Cz" font-weight="800" font-size="138" letter-spacing="6" fill="{B}" text-anchor="middle">JHCS</text>')
add(f'<path d="M{C-190},1076 H{C-22} M{C+22},1076 H{C+190}" stroke="{G}" stroke-width="4"/>'); star(C, 1076, 13)
add(f'<text x="{C}" y="1124" font-family="Cz" font-weight="700" font-size="35" letter-spacing="2" fill="{G}" text-anchor="middle">LOGICA · RATIO · INVENTIO</text>')

ff = "".join(f'@font-face{{font-family:Cz;font-weight:{w};src:url(data:font/woff2;base64,{b64(w)})}}' for w in (700, 800))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1600" viewBox="0 0 1600 1600"><style>{ff}</style>{"".join(o)}</svg>'
(A / "logo.svg").write_text(svg)
js = """const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1600}});
await p.setContent('<body style="margin:0;background:transparent">'+require('fs').readFileSync(process.argv[1],'utf8'));await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()"""
subprocess.run(["node", "-e", js, str(A / "logo.svg"), str(A / "logo.png")], check=True)
