# Genera bloques.json para el instalador de Medicapedia (_hematopedia): recuadro «Hoy · Hematopedia» en enf/ (es, en, ca).
import runpy, json, sys, html, os
from collections import defaultdict
R = os.path.dirname(os.path.abspath(__file__)); U = os.path.join(R, "..", "..")
d = runpy.run_path(os.path.join(U, "src/enlaces.py"))
T = {}
for l in open(os.path.join(U, "CATALOGO.txt"), encoding="utf-8"):
    if l.startswith("#") or "|" not in l: continue
    p = [x.strip() for x in l.split("|")]
    T[p[0] + "/" + p[3]] = (p[5], p[6], p[5], p[1] + "/" + p[4])
C = "#8c314b"; C2 = "#402b3c"
STY = ('<style>.hem{background:var(--papel);border:1px solid var(--linea);border-left:5px solid %s;border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}'
 '.hem p.hem-ey{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:%s}'
 '.hem h2{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}'
 '.hem p{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}'
 '.hem-btn{display:inline-block;background:%s;color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}'
 '.hem-btn:hover{background:%s}@media(prefers-color-scheme:dark){.hem p.hem-ey{color:#e8b9c6}}</style>') % (C, C, C, C2)
TX = {
 "es": dict(ey="Hoy · Hematopedia", h="{t}: diagnóstico y tratamiento hoy",
   p="Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías actualizadas, en Hematopedia, nuestra enciclopedia hermana de hematología.",
   btn="Ver la ficha en Hematopedia ↗"),
 "en": dict(ey="Today · Hematopedia", h="{t}: diagnosis and treatment today",
   p="Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources and guidelines, in Hematopedia, our sister encyclopedia of haematology.",
   btn="Read it on Hematopedia ↗"),
 "ca": dict(ey="Avui · Hematopedia", h="{t}: diagnòstic i tractament avui",
   p="Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies actualitzades, a Hematopedia, la nostra enciclopèdia germana d'hematologia (en castellà).",
   btn="Veure la fitxa a Hematopedia (en castellà) ↗"),
}
I = {"es": 0, "en": 1, "ca": 2}; PRE = {"es": "", "en": "en/", "ca": "ca/"}
e = html.escape
def url(k, lang): return f"https://hematopedia.com/en/{T[k][3]}/" if lang == "en" else f"https://hematopedia.com/{k}/"
rev = defaultdict(list)
for k, v in d["MEDICA"].items():
    for m in v: rev[m].append(k)
P = {}
for lang, x in TX.items():
    for m, ks in rev.items():
        t = T[ks[0]][I[lang]] if len(ks) == 1 else (d["MEDICA_EN"][m] if lang == "en" else d["MEDICA_T"][m])
        btns = "".join(f'<a class="hem-btn" href="{url(k, lang)}" target="_blank" rel="noopener">{e(x["btn"]) if len(ks)==1 else e(T[k][I[lang]]) + " ↗"}</a>' for k in ks)
        P[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="hem" aria-label="Hematopedia">{STY}<p class="hem-ey">{e(x["ey"])}</p>'
            f'<h2>{e(x["h"].format(t=t))}</h2><p>{e(x["p"])}</p>{btns}</section>')
json.dump({"paginas": P}, open(sys.argv[1], "w"), ensure_ascii=False)
print(len(P), "páginas;", len(rev), "enf")
