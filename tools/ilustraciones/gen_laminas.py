#!/usr/bin/env python3
"""Láminas propias de Hematopedia (SVG, castellano e inglés), escritas a mano en código para que sean exactas y ligeras.
Uso: python3 tools/ilustraciones/gen_laminas.py  ->  assets/img/lamina-{sangre,hemostasia,cascada,hematopoyesis}-{es,en}.svg
Paleta del diseño de Alex: sangre #8c314b, hemostasia #326879, oncología #644976, tinta #172e37, papel #f8f7f2."""
import math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "assets", "img")
INK, MUTE, PAPER = "#172e37", "#52666c", "#f8f7f2"
GRANATE, PETROL, VIOLET = "#8c314b", "#326879", "#644976"
RBC, RBC_D, RBC_L = "#c0383f", "#8e1f2b", "#e4797b"
FIB = "#c9962e"
SANS = "Arial, Helvetica, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=15, fill=INK, anchor="start", weight="normal", family=SANS, italic=False):
    lines = s.split("\n")
    st = ' font-style="italic"' if italic else ""
    if len(lines) == 1:
        return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{st}>{esc(s)}</text>'
    sp = "".join(f'<tspan x="{x}" dy="{0 if i == 0 else size * 1.22:.1f}">{esc(l)}</tspan>' for i, l in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{st}>{sp}</text>'


def leader(x1, y1, x2, y2, color=INK):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.2"/>'
            f'<circle cx="{x1}" cy="{y1}" r="3" fill="{color}"/>')


def rbc(x, y, r=22, rot=0, side=False):
    """Hematíe: disco bicóncavo (vista frontal con centro más claro) o de perfil (forma de pesa)."""
    if side:
        w, h = r * 1.05, r * 0.42
        return (f'<g transform="translate({x},{y}) rotate({rot})"><path d="M{-w},0 C{-w},{-h * 1.25} {-w * .35},{-h * 1.15} 0,{-h * .72} '
                f'C{w * .35},{-h * 1.15} {w},{-h * 1.25} {w},0 C{w},{h * 1.25} {w * .35},{h * 1.15} 0,{h * .72} C{-w * .35},{h * 1.15} {-w},{h * 1.25} {-w},0Z" '
                f'fill="{RBC}" stroke="{RBC_D}" stroke-width="1.2"/></g>')
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale(1,0.86)"><circle r="{r}" fill="{RBC}" stroke="{RBC_D}" stroke-width="1.3"/>'
            f'<circle r="{r * .48}" fill="url(#rbcc)"/></g>')


def platelet(x, y, r=7, active=False, rot=0):
    if not active:
        return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .62}" transform="rotate({rot} {x} {y})" fill="#d9b6e0" stroke="#8d5d99" stroke-width="1"/>'
    pts = []
    for i in range(16):
        a = 2 * math.pi * i / 16 + rot
        rr = r * (1.9 if i % 2 == 0 else 0.95)
        pts.append(f"{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="#cf9fdb" stroke="#7c4a8a" stroke-width="1" stroke-linejoin="round"/>'


def neutrophil(x, y, r=30):
    lobes = "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="{r * .27}" fill="#6b3f8f"/>' for dx, dy in ((-r * .38, -r * .05), (-r * .05, -r * .3), (r * .3, -r * .02), (r * .02, r * .3)))
    links = f'<path d="M{x - r * .38},{y - r * .05} L{x - r * .05},{y - r * .3} L{x + r * .3},{y - r * .02} L{x + r * .02},{y + r * .3}" stroke="#6b3f8f" stroke-width="{r * .12}" fill="none"/>'
    gran = "".join(f'<circle cx="{x + r * .75 * math.cos(a):.1f}" cy="{y + r * .75 * math.sin(a):.1f}" r="1.6" fill="#c9a7d8"/>' for a in [i * 0.7 for i in range(9)])
    return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#efe3f2" stroke="#9a78ab" stroke-width="1.4"/>{gran}{links}{lobes}</g>'


def lymphocyte(x, y, r=22):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#dde7f4" stroke="#6f89b5" stroke-width="1.4"/>'
            f'<circle cx="{x + r * .06}" cy="{y + r * .02}" r="{r * .8}" fill="#4a4f9c"/></g>')


def monocyte(x, y, r=34):
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#e8e4f0" stroke="#8b7fab" stroke-width="1.4"/>'
            f'<path d="M{x - r * .55},{y - r * .25} C{x - r * .5},{y - r * .75} {x + r * .55},{y - r * .75} {x + r * .55},{y - r * .1} '
            f'C{x + r * .55},{y + r * .45} {x + r * .1},{y + r * .55} {x - r * .05},{y + r * .25} C{x - r * .2},{y + r * .05} {x - r * .6},{y + r * .3} {x - r * .55},{y - r * .25}Z" fill="#5d4a8c"/></g>')


def eosinophil(x, y, r=28):
    gran = "".join(f'<circle cx="{x + rr * math.cos(a):.1f}" cy="{y + rr * math.sin(a):.1f}" r="2.6" fill="#e0703f"/>'
                   for k, (rr, n) in enumerate(((r * .78, 14), (r * .55, 10))) for a in [2 * math.pi * i / n + k for i in range(n)])
    return (f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#f6e2d6" stroke="#c08a6c" stroke-width="1.4"/>{gran}'
            f'<circle cx="{x - r * .3}" cy="{y}" r="{r * .3}" fill="#6b3f8f"/><circle cx="{x + r * .3}" cy="{y}" r="{r * .3}" fill="#6b3f8f"/></g>')


def basophil(x, y, r=26):
    gran = "".join(f'<circle cx="{x + rr * math.cos(a):.1f}" cy="{y + rr * math.sin(a):.1f}" r="3" fill="#2e2470"/>'
                   for k, (rr, n) in enumerate(((r * .72, 11), (r * .4, 7))) for a in [2 * math.pi * i / n + k for i in range(n)])
    return f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#e3dcef" stroke="#8172a8" stroke-width="1.4"/><circle cx="{x}" cy="{y}" r="{r * .45}" fill="#6b5a9a"/>{gran}</g>'


def defs():
    return (f'<defs><radialGradient id="rbcc"><stop offset="0" stop-color="{RBC_L}"/><stop offset="1" stop-color="{RBC}"/></radialGradient>'
            f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="{INK}"/></marker>'
            f'<marker id="arp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="{PETROL}"/></marker>'
            f'<marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="{GRANATE}"/></marker>'
            f'<marker id="arv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10z" fill="{VIOLET}"/></marker></defs>')


def svg(w, h, body, title, desc):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>{defs()}{body}</svg>\n')


# ------------------------------------------------------------------ 1. La sangre (lámina de portada)
L_SANGRE = {
    "es": dict(title="La sangre: componentes y coágulo", desc="Vaso sanguíneo abierto con plasma, glóbulos rojos, glóbulos blancos y plaquetas, y una lesión de la pared con plaquetas activadas y una red de fibrina que atrapa glóbulos rojos. A la izquierda, un tubo de sangre centrifugada con plasma, capa leucoplaquetaria y hematíes.",
               plasma="Plasma\nagua, proteínas, sales,\nfactores de coagulación", rbc="Glóbulos rojos (hematíes)\ntransportan oxígeno con la hemoglobina", rbcside="Hematíe de perfil:\ndisco bicóncavo",
               neu="Neutrófilo\nnúcleo con 3-5 lóbulos", lym="Linfocito", mono="Monocito", plt="Plaquetas en reposo", act="Plaquetas activadas\nadheridas a la lesión",
               fib="Red de fibrina:\nel coágulo atrapa hematíes", wall="Pared del vaso (endotelio)", injury="Lesión: se expone\nel colágeno",
               tube="Sangre centrifugada", tplasma="Plasma ≈ 55 %", tbuffy="Leucocitos y\nplaquetas < 1 %", trbc="Hematíes ≈ 45 %\n(hematocrito)", flow="Sentido del flujo"),
    "en": dict(title="Blood: components and clot", desc="An opened blood vessel with plasma, red cells, white cells and platelets, and an injured wall with activated platelets and a fibrin mesh trapping red cells. On the left, a centrifuged blood tube with plasma, buffy coat and red cells.",
               plasma="Plasma\nwater, proteins, salts,\nclotting factors", rbc="Red blood cells (erythrocytes)\ncarry oxygen with haemoglobin", rbcside="Red cell side view:\nbiconcave disc",
               neu="Neutrophil\nnucleus with 3-5 lobes", lym="Lymphocyte", mono="Monocyte", plt="Resting platelets", act="Activated platelets\nstuck to the injury",
               fib="Fibrin mesh:\nthe clot traps red cells", wall="Vessel wall (endothelium)", injury="Injury: collagen\nis exposed",
               tube="Centrifuged blood", tplasma="Plasma ≈ 55%", tbuffy="White cells and\nplatelets < 1%", trbc="Red cells ≈ 45%\n(haematocrit)", flow="Direction of flow"),
}


def lamina_sangre(lang):
    T = L_SANGRE[lang]
    W, H = 1200, 760
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    # tubo de hematocrito
    tx, ty, tw, th = 70, 150, 64, 420
    b.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="30" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    pl_h = th * .55
    b.append(f'<rect x="{tx + 4}" y="{ty + 26}" width="{tw - 8}" height="{pl_h - 26}" fill="#f2d98a"/>')
    b.append(f'<rect x="{tx + 4}" y="{ty + pl_h}" width="{tw - 8}" height="7" fill="#f4f1ea"/>')
    b.append(f'<path d="M{tx + 4},{ty + pl_h + 7} H{tx + tw - 4} V{ty + th - 30} A26,26 0 0 1 {tx + 4},{ty + th - 30}Z" fill="{RBC}"/>')
    b.append(text(tx + tw / 2, ty - 22, T["tube"], 15, INK, "middle", "bold"))
    b.append(leader(tx + tw, ty + 120, tx + tw + 30, ty + 120) + text(tx + tw + 36, ty + 125, T["tplasma"], 14))
    b.append(leader(tx + tw, ty + pl_h + 4, tx + tw + 30, ty + pl_h + 4) + text(tx + tw + 36, ty + pl_h + 9, T["tbuffy"], 14))
    b.append(leader(tx + tw, ty + 340, tx + tw + 30, ty + 340) + text(tx + tw + 36, ty + 345, T["trbc"], 14))
    # vaso
    vx0, vx1, top, bot = 330, 1160, 150, 600
    b.append(f'<path d="M{vx0},{top - 40} H{vx1} V{top} H{vx0}Z" fill="#e7b8bd"/>')
    b.append(f'<path d="M{vx0},{bot} H{vx1} V{bot + 40} H{vx0}Z" fill="#e7b8bd"/>')
    b.append(f'<rect x="{vx0}" y="{top}" width="{vx1 - vx0}" height="{bot - top}" fill="#f7e7c6"/>')
    n_end = (vx1 - vx0) // 46
    step = (vx1 - vx0) / n_end
    for k in range(n_end):  # endotelio
        x = vx0 + k * step
        b.append(f'<ellipse cx="{x + step / 2:.1f}" cy="{top - 6}" rx="{step / 2 - 2:.1f}" ry="6" fill="#d58f97" stroke="#b56872" stroke-width=".8"/>')
        if not (880 < x < 1060):
            b.append(f'<ellipse cx="{x + step / 2:.1f}" cy="{bot + 6}" rx="{step / 2 - 2:.1f}" ry="6" fill="#d58f97" stroke="#b56872" stroke-width=".8"/>')
    # lesión inferior: colágeno expuesto
    b.append(f'<path d="M900,{bot} q40,30 80,8 q40,-22 80,4 V{bot + 40} H900Z" fill="#f4e6c8"/>')
    for i in range(7):
        b.append(f'<path d="M{910 + i * 21},{bot + 30} q8,-12 16,0 t16,0" stroke="#d1b37a" stroke-width="2.2" fill="none"/>')
    random.seed(7)
    # hematíes circulando
    spots = [(380, 220), (450, 300), (400, 420), (520, 230), (560, 360), (480, 520), (610, 470), (650, 260), (700, 400), (760, 300), (740, 520),
             (820, 230), (840, 440), (420, 560), (620, 560), (880, 330), (960, 230), (1010, 330), (1080, 250), (1120, 380)]
    for i, (x, y) in enumerate(spots):
        b.append(rbc(x, y, 23 + random.random() * 3, random.randint(0, 180), side=(i in (5, 11))))
    # coágulo sobre la lesión
    for (x, y, act) in ((925, 585, 1), (950, 578, 1), (975, 590, 1), (1000, 580, 1), (1025, 588, 1), (1050, 582, 1), (940, 560, 1), (990, 556, 1), (1035, 560, 1)):
        b.append(platelet(x, y, 8, True, random.random()))
    for (x, y) in ((945, 525), (995, 515), (1045, 530), (970, 545)):
        b.append(rbc(x, y, 20, random.randint(0, 180)))
    for i in range(16):  # fibrina
        x1, y1 = 900 + random.random() * 170, 490 + random.random() * 100
        x2, y2 = x1 + (random.random() - .5) * 140, y1 + (random.random() - .5) * 70
        b.append(f'<path d="M{x1:.0f},{y1:.0f} Q{(x1 + x2) / 2 + 15:.0f},{(y1 + y2) / 2 - 12:.0f} {x2:.0f},{y2:.0f}" stroke="{FIB}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".95"/>')
    # leucocitos y plaquetas en reposo
    b.append(neutrophil(600, 300 + 10, 34))
    b.append(lymphocyte(800, 370, 25))
    b.append(monocyte(470, 400, 36))
    for (x, y) in ((690, 210), (720, 470), (540, 470), (880, 260), (900, 400), (650, 360), (380, 330), (1100, 320)):
        b.append(platelet(x, y, 8, False, random.randint(0, 180)))
    # flujo
    b.append(f'<line x1="360" y1="182" x2="470" y2="182" stroke="{MUTE}" stroke-width="2" marker-end="url(#ar)"/>' + text(480, 187, T["flow"], 13, MUTE))
    # rótulos superiores
    b.append(leader(520, 230, 520, 70) + text(520, 52, T["rbc"], 15, INK, "middle", "bold"))
    b.append(leader(1150, 175, 1150, 82, MUTE) + text(1150, 46, T["plasma"], 14, INK, "end"))
    b.append(leader(600, 290, 770, 104) + text(770, 76, T["neu"], 14, INK, "middle"))
    b.append(leader(690, 210, 930, 120) + text(940, 125, T["plt"], 14))
    b.append(leader(330 + 10, top - 22, 300, 108, MUTE))
    b.append(text(296, 104, T["wall"], 13, MUTE, "end"))
    # rótulos inferiores
    b.append(leader(470, 400, 470, 680) + text(470, 700, T["mono"], 14, INK, "middle"))
    b.append(leader(800, 370, 720, 680) + text(720, 700, T["lym"], 14, INK, "middle"))
    b.append(leader(480, 520, 610, 655) + text(610, 672, T["rbcside"], 13, INK, "middle"))
    b.append(leader(990, 556, 1050, 680) + text(1040, 700, T["act"], 14, INK, "middle"))
    b.append(leader(1060, 510, 1150, 470) + text(1170, 440, T["fib"], 14, INK, "end"))
    b.append(leader(940, 622, 900, 700) + text(892, 716, T["injury"], 13, MUTE, "end"))
    return svg(W, H, "".join(b), T["title"], T["desc"])


# ------------------------------------------------------------------ 2. Hemostasia en cuatro fases
L_HEMO = {
    "es": dict(title="La hemostasia en cuatro fases", desc="Cuatro viñetas: 1, vasoconstricción tras la lesión; 2, tapón plaquetario por adhesión mediante el factor de von Willebrand, activación y agregación con fibrinógeno; 3, coágulo de fibrina por la cascada de la coagulación iniciada por el factor tisular; 4, fibrinólisis por la plasmina, que deja productos de degradación como el dímero D.",
               p=[("1", "Vasoconstricción", "Segundos", "El vaso lesionado se contrae\ny reduce la pérdida de sangre."),
                  ("2", "Tapón plaquetario", "Hemostasia primaria · minutos", "Adhesión (FvW–GPIb al colágeno),\nactivación y agregación\n(fibrinógeno–GPIIb/IIIa)."),
                  ("3", "Coágulo de fibrina", "Hemostasia secundaria · minutos", "El factor tisular inicia la cascada:\nla trombina convierte el fibrinógeno\nen fibrina; el factor XIII la estabiliza."),
                  ("4", "Fibrinólisis", "Horas a días", "El t-PA activa el plasminógeno;\nla plasmina disuelve la fibrina y\nquedan los PDF y el dímero D.")],
               collagen="colágeno", vwf="FvW", tf="factor tisular", fib="fibrina", plasmin="plasmina", dd="dímero D",
               note="Plaquetas y coagulación actúan a la vez sobre la superficie de las plaquetas activadas (modelo celular)."),
    "en": dict(title="Haemostasis in four stages", desc="Four panels: 1, vasoconstriction after injury; 2, platelet plug through adhesion via von Willebrand factor, activation and aggregation with fibrinogen; 3, fibrin clot through the coagulation cascade started by tissue factor; 4, fibrinolysis by plasmin, leaving degradation products such as D-dimer.",
               p=[("1", "Vasoconstriction", "Seconds", "The injured vessel contracts\nand reduces blood loss."),
                  ("2", "Platelet plug", "Primary haemostasis · minutes", "Adhesion (VWF–GPIb to collagen),\nactivation and aggregation\n(fibrinogen–GPIIb/IIIa)."),
                  ("3", "Fibrin clot", "Secondary haemostasis · minutes", "Tissue factor starts the cascade:\nthrombin turns fibrinogen into\nfibrin; factor XIII stabilises it."),
                  ("4", "Fibrinolysis", "Hours to days", "t-PA activates plasminogen;\nplasmin dissolves the fibrin,\nleaving FDPs and D-dimer.")],
               collagen="collagen", vwf="VWF", tf="tissue factor", fib="fibrin", plasmin="plasmin", dd="D-dimer",
               note="Platelets and coagulation work together on the surface of activated platelets (cell-based model)."),
}


def lamina_hemostasia(lang):
    T = L_HEMO[lang]
    W, H = 1200, 470
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    pw, gap, y0 = 276, 18, 24
    random.seed(3)
    for i, (n, name, when, txt) in enumerate(T["p"]):
        x0 = 24 + i * (pw + gap)
        col = (GRANATE, VIOLET, PETROL, "#8a6d3b")[i]
        b.append(f'<rect x="{x0}" y="{y0}" width="{pw}" height="410" rx="10" fill="#fff" stroke="#d7dfdc"/>')
        b.append(f'<circle cx="{x0 + 30}" cy="{y0 + 34}" r="17" fill="{col}"/>' + text(x0 + 30, y0 + 40, n, 17, "#fff", "middle", "bold"))
        b.append(text(x0 + 56, y0 + 32, name, 19, INK, "start", "bold", SERIF))
        b.append(text(x0 + 56, y0 + 52, when, 12.5, col, "start", "bold"))
        # vaso en la viñeta
        cx, cy = x0 + pw / 2, y0 + 170
        vt, vb = cy - 70, cy + 70
        narrow = 26 if i == 0 else 0
        top = f'M{x0 + 16},{vt} L{cx - 50},{vt} Q{cx},{vt + narrow * 1.6} {cx + 50},{vt} L{x0 + pw - 16},{vt}'
        bott = f'M{x0 + 16},{vb} L{cx - 50},{vb} Q{cx},{vb - narrow * 1.6} {cx + 50},{vb} L{x0 + pw - 16},{vb}'
        b.append(f'<path d="{top} L{x0 + pw - 16},{vt - 22} L{x0 + 16},{vt - 22}Z" fill="#e7b8bd"/>')
        b.append(f'<path d="{bott} L{x0 + pw - 16},{vb + 22} L{x0 + 16},{vb + 22}Z" fill="#e7b8bd"/>')
        # relleno del lumen siguiendo el estrechamiento
        lumen = (f'M{x0 + 16},{vt} L{cx - 50},{vt} Q{cx},{vt + narrow * 1.6} {cx + 50},{vt} L{x0 + pw - 16},{vt} L{x0 + pw - 16},{vb} '
                 f'L{cx + 50},{vb} Q{cx},{vb - narrow * 1.6} {cx - 50},{vb} L{x0 + 16},{vb}Z')
        b.append(f'<path d="{lumen}" fill="#f7e7c6"/>')
        # lesión en la pared inferior
        b.append(f'<path d="M{cx - 34},{vb} q17,16 34,4 q17,-12 34,0 v22 h-68z" fill="#f4e6c8"/>')
        for k in range(4):
            b.append(f'<path d="M{cx - 30 + k * 16},{vb + 16} q5,-8 10,0" stroke="#d1b37a" stroke-width="2" fill="none"/>')
        b.append(text(cx + 44, vb + 18, T["collagen"], 11, MUTE))
        if i == 0:
            b.append(rbc(cx - 80, cy - 5, 16, 20) + rbc(cx + 85, cy + 10, 16, 70) + rbc(cx - 20, cy + 30, 16, 120))
            b.append(f'<path d="M{cx - 70},{vt - 34} L{cx - 18},{vt - 6}" stroke="{col}" stroke-width="2.4" marker-end="url(#arg)"/>')
            b.append(f'<path d="M{cx + 70},{vt - 34} L{cx + 18},{vt - 6}" stroke="{col}" stroke-width="2.4" marker-end="url(#arg)"/>')
        if i >= 1:
            for k, dx in enumerate((-28, -12, 4, 20, -20, 0, 14)):
                yy = vb - 8 - (0 if k < 4 else 16)
                b.append(platelet(cx + dx, yy, 7, True, k))
            if i == 1:
                b.append(platelet(cx - 80, cy - 20, 7, False, 20) + platelet(cx + 70, cy - 30, 7, False, 80) + platelet(cx + 30, cy - 50, 7, False, 0))
                b.append(f'<path d="M{cx - 40},{vb - 2} q-6,-14 4,-22" stroke="{VIOLET}" stroke-width="2" fill="none"/>' + text(cx - 92, vb - 26, T["vwf"], 12, VIOLET, "start", "bold"))
                b.append(rbc(cx + 90, cy + 20, 15, 40))
        if i == 2:
            for k in range(11):
                x1, y1 = cx - 60 + random.random() * 120, vb - 70 + random.random() * 60
                b.append(f'<path d="M{x1:.0f},{y1:.0f} q{random.randint(-30, 30)},{random.randint(-20, 20)} {random.randint(-60, 60)},{random.randint(-25, 25)}" stroke="{FIB}" stroke-width="2" fill="none"/>')
            b.append(rbc(cx - 25, vb - 45, 13, 30) + rbc(cx + 18, vb - 50, 13, 100))
            b.append(text(cx - 74, vb + 18, T["tf"], 11, PETROL, "start", "bold"))
            b.append(text(cx + 64, cy - 40, T["fib"], 12.5, "#8a6d3b", "start", "bold"))
        if i == 3:
            for k in range(9):
                x1, y1 = cx - 55 + random.random() * 110, vb - 60 + random.random() * 50
                b.append(f'<path d="M{x1:.0f},{y1:.0f} l{random.randint(6, 16)},{random.randint(-8, 8)}" stroke="{FIB}" stroke-width="2" stroke-linecap="round" opacity=".7"/>')
            for k in range(6):
                b.append(f'<circle cx="{cx - 70 + k * 26}" cy="{cy - 40 + (k % 2) * 16}" r="3" fill="{FIB}"/>')
            b.append(f'<g><ellipse cx="{cx - 70}" cy="{cy - 16}" rx="16" ry="11" fill="#9fc3cf" stroke="{PETROL}"/>' + text(cx - 70, cy - 32, T["plasmin"], 12, PETROL, "middle", "bold") + '</g>')
            b.append(text(cx + 30, cy - 52, T["dd"], 12.5, "#8a6d3b", "start", "bold"))
        b.append(text(x0 + 18, y0 + 318, txt, 14.5, INK))
    b.append(text(W / 2, 458, T["note"], 13, MUTE, "middle", italic=True))
    return svg(W, H, "".join(b), T["title"], T["desc"])


# ------------------------------------------------------------------ 3. Cascada de la coagulación
L_CASC = {
    "es": dict(title="La cascada de la coagulación y la fibrinólisis", desc="Esquema de la coagulación: la vía extrínseca (factor tisular y factor VII) y la vía intrínseca o de contacto (factores XII, XI, IX y VIII) activan el factor X; en la vía común, el complejo protrombinasa (Xa y Va) convierte la protrombina en trombina, que transforma el fibrinógeno en fibrina, estabilizada por el factor XIII. La trombina refuerza su propia formación activando V, VIII y XI. Los inhibidores naturales y la fibrinólisis frenan el proceso. El TP explora la vía extrínseca y común; el TTPa, la intrínseca y común.",
               intr="Vía intrínseca (contacto)", extr="Vía extrínseca", common="Vía común", tf="Factor tisular", injury="Lesión del vaso",
               contact="Superficie con carga negativa\n(precalicreína, CAPM)", tenase="Tenasa intrínseca\nIXa + VIIIa", prot="Protrombinasa\nXa + Va",
               pt="TP / INR", ptt="TTPa", thr="Trombina (IIa)", prothr="Protrombina (II)", fbg="Fibrinógeno (I)", fbn="Fibrina", fbn_st="Fibrina estabilizada",
               feedback="La trombina se amplifica:\nactiva V, VIII, XI\ny las plaquetas", cofac="Ca²⁺ y fosfolípidos de las plaquetas activadas",
               vk="K", vk_note="dependientes de vitamina K (también proteínas C y S): los frena el Sintrom o la warfarina",
               inh="Inhibidores naturales", at="Antitrombina: IIa, Xa, IXa, XIa (la potencia la heparina)", pcs="Proteína C activada + proteína S: Va y VIIIa", tfpi="TFPI: factor tisular–VIIa y Xa",
               fibl="Fibrinólisis", plg="Plasminógeno", pls="Plasmina", tpa="t-PA, u-PA", pdf="PDF y dímero D", pai="PAI-1 y α2-antiplasmina frenan la fibrinólisis",
               doac="Anticoagulantes directos: anti-Xa (apixabán, rivaroxabán, edoxabán) y anti-IIa (dabigatrán)"),
    "en": dict(title="The coagulation cascade and fibrinolysis", desc="Diagram of coagulation: the extrinsic pathway (tissue factor and factor VII) and the intrinsic or contact pathway (factors XII, XI, IX and VIII) activate factor X; in the common pathway the prothrombinase complex (Xa and Va) turns prothrombin into thrombin, which converts fibrinogen into fibrin, stabilised by factor XIII. Thrombin boosts its own generation by activating V, VIII and XI. Natural inhibitors and fibrinolysis hold the process in check. The PT tests the extrinsic and common pathways; the aPTT, the intrinsic and common pathways.",
               intr="Intrinsic (contact) pathway", extr="Extrinsic pathway", common="Common pathway", tf="Tissue factor", injury="Vessel injury",
               contact="Negatively charged surface\n(prekallikrein, HMWK)", tenase="Intrinsic tenase\nIXa + VIIIa", prot="Prothrombinase\nXa + Va",
               pt="PT / INR", ptt="aPTT", thr="Thrombin (IIa)", prothr="Prothrombin (II)", fbg="Fibrinogen (I)", fbn="Fibrin", fbn_st="Stabilised fibrin",
               feedback="Thrombin amplifies itself:\nit activates V, VIII, XI\nand platelets", cofac="Ca²⁺ and phospholipids of activated platelets",
               vk="K", vk_note="vitamin K-dependent (also proteins C and S): blocked by warfarin or acenocoumarol",
               inh="Natural inhibitors", at="Antithrombin: IIa, Xa, IXa, XIa (boosted by heparin)", pcs="Activated protein C + protein S: Va and VIIIa", tfpi="TFPI: tissue factor–VIIa and Xa",
               fibl="Fibrinolysis", plg="Plasminogen", pls="Plasmin", tpa="t-PA, u-PA", pdf="FDPs and D-dimer", pai="PAI-1 and α2-antiplasmin restrain fibrinolysis",
               doac="Direct anticoagulants: anti-Xa (apixaban, rivaroxaban, edoxaban) and anti-IIa (dabigatran)"),
}


def box(x, y, w, h, label, fill="#fff", stroke=INK, size=16, bold=True, color=INK, rx=8):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
            + text(x + w / 2, y + h / 2 + size * .36 - (size * .61 if "\n" in label else 0), label, size, color, "middle", "bold" if bold else "normal"))


def factor(x, y, f, act, vk=False, col=PETROL):
    """Factor inactivo → activo, en dos pastillas unidas por una flecha."""
    s = (f'<rect x="{x}" y="{y}" width="62" height="34" rx="17" fill="#fff" stroke="{col}" stroke-width="1.6"/>' + text(x + 31, y + 23, f, 16, col, "middle", "bold")
         + f'<line x1="{x + 66}" y1="{y + 17}" x2="{x + 92}" y2="{y + 17}" stroke="{col}" stroke-width="2" marker-end="url(#arp)"/>'
         + f'<rect x="{x + 96}" y="{y}" width="66" height="34" rx="17" fill="{col}"/>' + text(x + 129, y + 23, act, 16, "#fff", "middle", "bold"))
    if vk:
        s += f'<circle cx="{x + 60}" cy="{y + 2}" r="9" fill="#e9b44c" stroke="#8a6d3b"/>' + text(x + 60, y + 6.5, "K", 11, INK, "middle", "bold")
    return s


def lamina_cascada(lang):
    T = L_CASC[lang]
    W, H = 1200, 975
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    # bandas de vías
    b.append(f'<rect x="24" y="20" width="560" height="430" rx="12" fill="#eef2f7" stroke="#c5d0dd"/>' + text(44, 50, T["intr"], 19, VIOLET, "start", "bold", SERIF))
    b.append(f'<rect x="616" y="20" width="560" height="300" rx="12" fill="#f6ecee" stroke="#e1c7cd"/>' + text(636, 50, T["extr"], 19, GRANATE, "start", "bold", SERIF))
    b.append(f'<rect x="24" y="470" width="1152" height="250" rx="12" fill="#e9f1f3" stroke="#c2d6db"/>' + text(44, 500, T["common"], 19, PETROL, "start", "bold", SERIF))
    # intrínseca
    b.append(text(60, 88, T["contact"], 13.5, MUTE))
    b.append(factor(70, 120, "XII", "XIIa", col=VIOLET))
    b.append(f'<path d="M232,137 C262,137 262,190 232,190" stroke="{VIOLET}" stroke-width="2" fill="none" marker-end="url(#arv)"/>')
    b.append(factor(70, 175, "XI", "XIa", col=VIOLET))
    b.append(f'<path d="M232,192 C262,192 262,245 232,245" stroke="{VIOLET}" stroke-width="2" fill="none" marker-end="url(#arv)"/>')
    b.append(factor(70, 230, "IX", "IXa", True, col=VIOLET))
    b.append(box(300, 222, 180, 54, T["tenase"], "#fff", VIOLET, 14, True, VIOLET))
    b.append(f'<line x1="232" y1="247" x2="296" y2="247" stroke="{VIOLET}" stroke-width="2" marker-end="url(#arv)"/>')
    b.append(factor(380, 310, "VIII", "VIIIa", col=VIOLET))
    b.append(f'<line x1="500" y1="308" x2="462" y2="280" stroke="{VIOLET}" stroke-width="2" marker-end="url(#arv)"/>')
    b.append(text(60, 380, T["cofac"], 13, MUTE, italic=True))
    # extrínseca
    b.append(text(640, 88, T["injury"], 14, GRANATE, "start", "bold"))
    b.append(box(640, 105, 170, 44, T["tf"], "#fff", GRANATE, 15, True, GRANATE))
    b.append(f'<line x1="815" y1="127" x2="870" y2="127" stroke="{GRANATE}" stroke-width="2" marker-end="url(#arg)"/>')
    b.append(factor(875, 110, "VII", "VIIa", True, col=GRANATE))
    b.append(box(820, 190, 220, 44, ("FT–VIIa" if lang == "es" else "TF–VIIa"), "#fff", GRANATE, 15, True, GRANATE))
    b.append(f'<line x1="955" y1="148" x2="935" y2="186" stroke="{GRANATE}" stroke-width="2" marker-end="url(#arg)"/>')
    # FT-VIIa activa IX (vía alternativa)
    b.append(f'<path d="M820,226 C760,290 620,290 540,290 L230,290 C205,290 200,284 200,270" stroke="{GRANATE}" stroke-width="1.6" stroke-dasharray="6 5" fill="none" marker-end="url(#arg)"/>')
    # convergencia en X
    b.append(f'<path d="M330,276 C330,430 460,520 516,545" stroke="{VIOLET}" stroke-width="2.4" fill="none" marker-end="url(#arv)"/>')
    b.append(f'<path d="M930,234 C930,420 760,520 690,545" stroke="{GRANATE}" stroke-width="2.4" fill="none" marker-end="url(#arg)"/>')
    b.append(factor(520, 530, "X", "Xa", True))
    b.append(box(730, 522, 170, 54, T["prot"], "#fff", PETROL, 14, True, PETROL))
    b.append(f'<line x1="682" y1="547" x2="726" y2="547" stroke="{PETROL}" stroke-width="2" marker-end="url(#arp)"/>')
    b.append(factor(930, 500, "V", "Va"))
    b.append(f'<line x1="990" y1="536" x2="905" y2="545" stroke="{PETROL}" stroke-width="2" marker-end="url(#arp)"/>')
    b.append(box(560, 610, 180, 40, T["prothr"], "#fff", PETROL, 15, True, PETROL))
    b.append(f'<circle cx="736" cy="612" r="9" fill="#e9b44c" stroke="#8a6d3b"/>' + text(736, 616.5, "K", 11, INK, "middle", "bold"))
    b.append(f'<line x1="745" y1="630" x2="800" y2="630" stroke="{PETROL}" stroke-width="2.4" marker-end="url(#arp)"/>')
    b.append(box(805, 608, 170, 44, T["thr"], PETROL, PETROL, 16, True, "#fff"))
    b.append(f'<line x1="815" y1="578" x2="845" y2="604" stroke="{PETROL}" stroke-width="2" marker-end="url(#arp)"/>')
    b.append(box(60, 610, 180, 40, T["fbg"], "#fff", "#8a6d3b", 15, True, "#8a6d3b"))
    b.append(f'<path d="M890,656 C890,700 300,700 250,662" stroke="#8a6d3b" stroke-width="2.4" fill="none" marker-end="url(#ar)"/>')
    b.append(f'<line x1="244" y1="630" x2="298" y2="630" stroke="#8a6d3b" stroke-width="2.4" marker-end="url(#ar)"/>')
    b.append(box(302, 610, 110, 40, T["fbn"], "#f3e2bd", "#8a6d3b", 15, True, "#5b3d17"))
    b.append(f'<line x1="416" y1="630" x2="436" y2="630" stroke="#8a6d3b" stroke-width="2.4" marker-end="url(#ar)"/>')
    b.append(text(445, 600, "XIIIa", 13, "#8a6d3b", "start", "bold"))
    # fibrina estabilizada (malla)
    mx, my = 455, 612
    b.append(f'<rect x="{mx}" y="{my - 2}" width="88" height="40" rx="8" fill="#f3e2bd" stroke="#8a6d3b" stroke-width="1.6"/>')
    for k in range(5):
        b.append(f'<line x1="{mx + 6 + k * 18}" y1="{my + 2}" x2="{mx + 20 + k * 14}" y2="{my + 34}" stroke="{FIB}" stroke-width="2"/>')
        b.append(f'<line x1="{mx + 4}" y1="{my + 6 + k * 6}" x2="{mx + 84}" y2="{my + 10 + k * 5}" stroke="{FIB}" stroke-width="1.4"/>')
    b.append(text(mx + 44, my + 58, T["fbn_st"], 13, "#5b3d17", "middle", "bold"))
    # retroalimentación de la trombina
    b.append(f'<path d="M978,622 C1040,622 1060,600 1060,540" stroke="{PETROL}" stroke-width="1.6" stroke-dasharray="6 5" fill="none" marker-end="url(#arp)"/>')
    b.append(text(992, 662, T["feedback"], 12.5, PETROL, "start", "bold"))
    # TP y TTPa
    b.append(f'<path d="M640,338 H1160" stroke="{GRANATE}" stroke-width="5" opacity=".5"/>' + text(1160, 358, T["pt"] + (" · extrínseca + común" if lang == "es" else " · extrinsic + common"), 13.5, GRANATE, "end", "bold"))
    b.append(f'<path d="M44,420 H570" stroke="{VIOLET}" stroke-width="5" opacity=".5"/>' + text(44, 440, T["ptt"] + (" · intrínseca + común" if lang == "es" else " · intrinsic + common"), 13.5, VIOLET, "start", "bold"))
    # leyenda vitamina K
    b.append(f'<circle cx="60" cy="745" r="9" fill="#e9b44c" stroke="#8a6d3b"/>' + text(60, 749.5, "K", 11, INK, "middle", "bold") + text(78, 750, ("Factores II, VII, IX y X " if lang == "es" else "Factors II, VII, IX and X ") + T["vk_note"], 13.5, INK))
    b.append(text(44, 772, T["doac"], 13.5, PETROL, italic=True))
    # inhibidores y fibrinólisis
    b.append(f'<rect x="24" y="805" width="560" height="150" rx="12" fill="#fff" stroke="#d7dfdc"/>' + text(44, 835, T["inh"], 17, INK, "start", "bold", SERIF))
    for k, s in enumerate((T["at"], T["pcs"], T["tfpi"])):
        b.append(f'<rect x="46" y="{853 + k * 30}" width="14" height="4" fill="#b3261e"/>' + text(70, 861 + k * 30, s, 13.5, INK))
    b.append(f'<rect x="616" y="805" width="560" height="150" rx="12" fill="#fff" stroke="#d7dfdc"/>' + text(636, 835, T["fibl"], 17, INK, "start", "bold", SERIF))
    b.append(box(640, 855, 140, 38, T["plg"], "#fff", PETROL, 14, True, PETROL))
    b.append(f'<line x1="784" y1="874" x2="836" y2="874" stroke="{PETROL}" stroke-width="2" marker-end="url(#arp)"/>' + text(810, 850, T["tpa"], 12, PETROL, "middle", "bold"))
    b.append(box(840, 855, 110, 38, T["pls"], PETROL, PETROL, 14, True, "#fff"))
    b.append(f'<line x1="954" y1="874" x2="996" y2="874" stroke="#8a6d3b" stroke-width="2" marker-end="url(#ar)"/>')
    b.append(box(1000, 855, 160, 38, T["pdf"], "#f3e2bd", "#8a6d3b", 14, True, "#5b3d17"))
    b.append(text(640, 927, T["pai"], 13, "#b3261e"))
    return svg(W, H, "".join(b), T["title"], T["desc"])


# ------------------------------------------------------------------ 4. Hematopoyesis
L_HEMA = {
    "es": dict(title="La hematopoyesis: de la célula madre a las células de la sangre", desc="Árbol de la hematopoyesis en la médula ósea: la célula madre hematopoyética se autorrenueva y da lugar a progenitores multipotentes; el progenitor mieloide común origina el progenitor megacariocítico-eritroide (megacariocito y plaquetas; eritroblasto, reticulocito y hematíe) y el progenitor granulocítico-monocítico (neutrófilo, eosinófilo, basófilo y monocito, que en los tejidos pasa a macrófago); el progenitor linfoide común origina los linfocitos B (célula plasmática), los linfocitos T, que maduran en el timo, y las células NK.",
               marrow="Médula ósea", blood="Sangre", tissue="Tejidos",
               hsc="Célula madre\nhematopoyética", self="autorrenovación", mpp="Progenitor\nmultipotente", cmp="Progenitor mieloide\ncomún", clp="Progenitor linfoide\ncomún",
               mep="Progenitor megacariocítico-\neritroide", gmp="Progenitor granulocítico-\nmonocítico",
               mk="Megacariocito", plt="Plaquetas", ebl="Eritroblasto", ret="Reticulocito", rbc="Hematíe",
               neu="Neutrófilo", eos="Eosinófilo", bas="Basófilo", mono="Monocito", mac="Macrófago",
               b="Linfocito B", pc="Célula plasmática", t="Linfocito T\n(madura en el timo)", nk="Célula NK",
               epo="eritropoyetina (riñón)", tpo="trombopoyetina (hígado)", gcsf="G-CSF",
               fig="Cada día la médula fabrica unos 200 000 millones de hematíes (≈ 2 millones por segundo)\ny unos 100 000 millones de plaquetas y de neutrófilos."),
    "en": dict(title="Haematopoiesis: from stem cell to blood cells", desc="Tree of haematopoiesis in the bone marrow: the haematopoietic stem cell self-renews and gives rise to multipotent progenitors; the common myeloid progenitor produces the megakaryocyte-erythroid progenitor (megakaryocyte and platelets; erythroblast, reticulocyte and red cell) and the granulocyte-monocyte progenitor (neutrophil, eosinophil, basophil and monocyte, which becomes a macrophage in tissues); the common lymphoid progenitor produces B lymphocytes (plasma cell), T lymphocytes, which mature in the thymus, and NK cells.",
               marrow="Bone marrow", blood="Blood", tissue="Tissues",
               hsc="Haematopoietic\nstem cell", self="self-renewal", mpp="Multipotent\nprogenitor", cmp="Common myeloid\nprogenitor", clp="Common lymphoid\nprogenitor",
               mep="Megakaryocyte-erythroid\nprogenitor", gmp="Granulocyte-monocyte\nprogenitor",
               mk="Megakaryocyte", plt="Platelets", ebl="Erythroblast", ret="Reticulocyte", rbc="Red cell",
               neu="Neutrophil", eos="Eosinophil", bas="Basophil", mono="Monocyte", mac="Macrophage",
               b="B lymphocyte", pc="Plasma cell", t="T lymphocyte\n(matures in the thymus)", nk="NK cell",
               epo="erythropoietin (kidney)", tpo="thrombopoietin (liver)", gcsf="G-CSF",
               fig="Every day the marrow makes about 200 billion red cells (≈ 2 million per second)\nand about 100 billion platelets and neutrophils."),
}


def stemcell(x, y, r=30, fill="#f3dfe5", stroke=GRANATE):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/><circle cx="{x}" cy="{y}" r="{r * .55}" fill="{stroke}" opacity=".8"/>'


def lamina_hematopoyesis(lang):
    T = L_HEMA[lang]
    W, H = 1200, 900
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    # bandas: médula (izquierda), sangre, tejidos
    b.append(f'<rect x="20" y="20" width="700" height="800" rx="14" fill="#f6ecee" stroke="#e1c7cd"/>' + text(40, 52, T["marrow"], 19, GRANATE, "start", "bold", SERIF))
    b.append(f'<rect x="732" y="20" width="300" height="800" rx="14" fill="#fbf3e4" stroke="#ead7b4"/>' + text(752, 52, T["blood"], 19, "#8a6d3b", "start", "bold", SERIF))
    b.append(f'<rect x="1044" y="20" width="136" height="800" rx="14" fill="#eef2f7" stroke="#c5d0dd"/>' + text(1060, 52, T["tissue"], 19, VIOLET, "start", "bold", SERIF))

    def arrow(x1, y1, x2, y2, col=INK):
        mk = {INK: "ar", PETROL: "arp", GRANATE: "arg", VIOLET: "arv"}[col]
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="1.8" marker-end="url(#{mk})"/>'

    # célula madre y progenitores
    b.append(stemcell(90, 430, 34) + text(90, 488, T["hsc"], 14, INK, "middle", "bold"))
    b.append(f'<path d="M70,398 C40,350 140,350 110,398" stroke="{GRANATE}" stroke-width="1.6" fill="none" marker-end="url(#arg)"/>' + text(90, 346, T["self"], 12.5, GRANATE, "middle", italic=True))
    b.append(arrow(126, 430, 186, 430, GRANATE))
    b.append(stemcell(220, 430, 28, "#f3e6ea") + text(220, 482, T["mpp"], 13.5, INK, "middle"))
    b.append(arrow(246, 412, 316, 282, GRANATE) + arrow(246, 448, 316, 640, GRANATE))
    b.append(stemcell(340, 262, 26, "#f6e5d8", "#a25c32") + text(340, 220, T["cmp"], 13.5, INK, "middle", "bold"))
    b.append(stemcell(340, 660, 26, "#e3e4f3", VIOLET) + text(340, 712, T["clp"], 13.5, INK, "middle", "bold"))
    # MEP y GMP
    b.append(arrow(364, 250, 440, 160, "#a25c32".replace("#a25c32", GRANATE)) + arrow(364, 274, 440, 380, GRANATE))
    b.append(stemcell(470, 150, 24, "#f6dede", RBC_D) + text(470, 110, T["mep"], 12.5, INK, "middle"))
    b.append(stemcell(470, 390, 24, "#efe3f2", "#7c4a8a") + text(470, 436, T["gmp"], 12.5, INK, "middle"))
    # megacariocito → plaquetas
    b.append(arrow(494, 140, 580, 104, GRANATE))
    mk = (f'<circle cx="615" cy="96" r="30" fill="#e8d6ee" stroke="#7c4a8a" stroke-width="1.5"/>'
          f'<path d="M598,86 q10,-14 22,-4 q12,-10 16,8 q8,14 -6,20 q-12,10 -24,0 q-14,-6 -8,-24z" fill="#6b3f8f"/>')
    b.append(mk + text(615, 146, T["mk"], 13, INK, "middle"))
    b.append(arrow(648, 96, 780, 96, GRANATE))
    for k, (dx, dy) in enumerate(((800, 88), (822, 102), (842, 86), (818, 80))):
        b.append(platelet(dx, dy, 7, False, k * 40))
    b.append(text(870, 100, T["plt"], 14, INK, "start", "bold"))
    b.append(text(615, 66, T["tpo"], 11.5, MUTE, "middle", italic=True))
    # eritroide
    b.append(arrow(494, 158, 560, 200, GRANATE))
    b.append(f'<circle cx="590" cy="210" r="20" fill="#e9a0a0" stroke="{RBC_D}" stroke-width="1.4"/><circle cx="590" cy="210" r="9" fill="#5d2f63"/>' + text(590, 248, T["ebl"], 13, INK, "middle"))
    b.append(text(590, 180, T["epo"], 11.5, MUTE, "middle", italic=True))
    b.append(arrow(612, 210, 660, 210, GRANATE))
    b.append(f'<circle cx="685" cy="210" r="18" fill="{RBC}" stroke="{RBC_D}" stroke-width="1.3"/>' + "".join(f'<circle cx="{685 + dx}" cy="{210 + dy}" r="1.5" fill="#5d2f63"/>' for dx, dy in ((-5, -4), (4, 2), (-1, 6), (6, -6))) + text(685, 248, T["ret"], 13, INK, "middle"))
    b.append(arrow(705, 210, 790, 210, GRANATE))
    b.append(rbc(815, 210, 20, 10) + text(845, 215, T["rbc"], 14, INK, "start", "bold"))
    # granulocitos y monocito
    rows = [(300, T["neu"], neutrophil, 22), (360, T["eos"], eosinophil, 21), (420, T["bas"], basophil, 20), (490, T["mono"], monocyte, 24)]
    for (yy, name, fn, r) in rows:
        b.append(f'<path d="M494,390 C540,390 560,{yy} 600,{yy}" stroke="#7c4a8a" stroke-width="1.6" fill="none"/>')
        b.append(f'<circle cx="625" cy="{yy}" r="13" fill="#efe3f2" stroke="#7c4a8a"/><circle cx="625" cy="{yy}" r="7" fill="#7c4a8a" opacity=".7"/>')
        b.append(arrow(640, yy, 780, yy, VIOLET))
        b.append(fn(810, yy, r) + text(842, yy + 5, name, 14, INK, "start", "bold"))
    b.append(text(700, 290, T["gcsf"], 11.5, MUTE, "middle", italic=True))
    b.append(f'<path d="M925,490 C980,490 1010,490 1062,490" stroke="{VIOLET}" stroke-width="1.8" stroke-dasharray="5 4" fill="none" marker-end="url(#arv)"/>')
    mac = (f'<path d="M1078,470 q30,-22 60,-4 q22,16 6,36 q-10,24 -40,18 q-32,-2 -34,-26 q-6,-14 8,-24z" fill="#e8e4f0" stroke="#8b7fab" stroke-width="1.4"/>'
           f'<ellipse cx="1110" cy="490" rx="14" ry="10" fill="#5d4a8c"/>')
    b.append(mac + text(1112, 540, T["mac"], 13, INK, "middle", "bold"))
    # linfoide
    b.append(arrow(364, 650, 760, 600, VIOLET) + lymphocyte(790, 600, 20) + text(818, 605, T["b"], 14, INK, "start", "bold"))
    b.append(f'<path d="M905,600 C980,600 1010,600 1060,600" stroke="{VIOLET}" stroke-width="1.8" stroke-dasharray="5 4" fill="none" marker-end="url(#arv)"/>')
    pc = (f'<ellipse cx="1112" cy="600" rx="30" ry="22" fill="#d9dcef" stroke="#6f89b5" stroke-width="1.4"/><circle cx="1124" cy="600" r="11" fill="#3e4590"/>'
          + "".join(f'<line x1="{1124 + 11 * math.cos(a):.1f}" y1="{600 + 11 * math.sin(a):.1f}" x2="{1124 + 5 * math.cos(a):.1f}" y2="{600 + 5 * math.sin(a):.1f}" stroke="#c9cdee" stroke-width="1.4"/>' for a in [i * math.pi / 4 for i in range(8)]))
    b.append(pc + text(1112, 646, T["pc"], 12.5, INK, "middle", "bold"))
    b.append(arrow(366, 662, 760, 680, VIOLET) + lymphocyte(790, 682, 20) + text(818, 687, T["t"], 14, INK, "start", "bold"))
    b.append(arrow(364, 672, 760, 760, VIOLET) + f'<circle cx="790" cy="764" r="22" fill="#dde7f4" stroke="#6f89b5" stroke-width="1.4"/><circle cx="786" cy="762" r="15" fill="#4a4f9c"/>'
             + "".join(f'<circle cx="{790 + 18 * math.cos(a):.1f}" cy="{764 + 18 * math.sin(a):.1f}" r="2" fill="#b0499b"/>' for a in (0.3, 1.5, 2.6, 4.2, 5.4)) + text(818, 769, T["nk"], 14, INK, "start", "bold"))
    b.append(text(600, 862, T["fig"], 14, INK, "middle"))
    return svg(W, H, "".join(b), T["title"], T["desc"])


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("sangre", lamina_sangre), ("hemostasia", lamina_hemostasia), ("cascada", lamina_cascada), ("hematopoyesis", lamina_hematopoyesis)):
        for lang in ("es", "en"):
            p = os.path.join(OUT, f"lamina-{name}-{lang}.svg")
            open(p, "w", encoding="utf-8").write(fn(lang))
            print(p, os.path.getsize(p))
