"""Monta src/imagenes.json y tools/remoto.json a partir de:
 - tools/fotos_hem_eleccion.json (clave -> nombre de archivo de Commons elegido a mano)
 - tools/fotos_hem_pool.json (metadatos de Commons reunidos con fotos_hem_pool.py / fotos_hem_buscar.py)
 - tools/unsplash/hem.tsv (fotos de Unsplash elegidas a mano)
 - tools/fotos_hem_autores.json (correcciones manuales de autor, opcional)
Comprueba que no se repita ninguna imagen y que las claves existan en CATALOGO.txt."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(R, "tools")
keys = {l.rstrip("\n").split("|")[9] for l in open(os.path.join(R, "CATALOGO.txt"), encoding="utf-8") if not l.startswith("#") and l.count("|") >= 9}
pool = json.load(open(os.path.join(T, "fotos_hem_pool.json"))); pool.pop("_hechas", None)
el = json.load(open(os.path.join(T, "fotos_hem_eleccion.json")))
fix = json.load(open(os.path.join(T, "fotos_hem_autores.json"))) if os.path.exists(os.path.join(T, "fotos_hem_autores.json")) else {}
IMG, rem, err = {}, {}, []

def limpia(a):
    a = re.sub(r"\s+", " ", a or "").strip()
    a = re.sub(r"\s*\(talk\)|\s*\(\s*\)", "", a)
    return a or "Autor desconocido"

usados = set()
for k, f in sorted(el.items()):
    if not f: continue
    if k not in keys: err.append("clave desconocida " + k); continue
    v = pool.get(f)
    if not v: err.append("sin metadatos " + k + " " + f); continue
    if f in usados: err.append("repetida " + f); continue
    usados.add(f)
    url = v["thumb"].split("?")[0].replace("thumb.wikimedia.org", "upload.wikimedia.org")
    if not url.startswith("https://upload.wikimedia.org/"): err.append("url " + url); continue
    w, h = v["w"], v["h"]
    if w > 1200: h = round(h * 1200 / w); w = 1200
    lic = v["license"]
    if lic.lower() in ("public domain", "pd") or lic.lower().startswith("pd-"): lic = "Public domain"
    IMG[k] = {"file": v["file"], "artist": fix.get(f, limpia(v["artist"])), "license": lic, "license_url": v.get("license_url", ""),
              "page": v["page"], "desc": v.get("desc", "")[:200], "via": "commons", "w": w, "h": h, "remoto": True}
    rem[k] = url
for l in open(os.path.join(T, "unsplash", "hem.tsv"), encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    k, uid, foto, ow, oh, art, slug, desc = l.rstrip("\n").split("\t")
    if k not in keys: err.append("clave desconocida " + k); continue
    if k in IMG: err.append("doble (Commons y Unsplash) " + k); continue
    if uid in usados: err.append("repetida " + uid); continue
    usados.add(uid)
    rem[k] = f"https://images.unsplash.com/{foto}?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=1200"
    IMG[k] = {"file": uid, "artist": art, "license": "Licencia Unsplash", "license_url": "https://unsplash.com/license",
              "page": "https://unsplash.com/photos/" + slug, "desc": desc, "via": "unsplash", "source": "Unsplash",
              "w": 1200, "h": round(int(oh) * 1200 / int(ow)), "remoto": True}
for e in err: print("ERROR", e)
json.dump(rem, open(os.path.join(T, "remoto.json"), "w"), indent=0, sort_keys=True)
json.dump(IMG, open(os.path.join(R, "src", "imagenes.json"), "w"), ensure_ascii=False, indent=1, sort_keys=True)
nc = sum(1 for v in IMG.values() if v["via"] == "commons")
print(f"con imagen {len(IMG)} (Commons {nc}, Unsplash {len(IMG)-nc}); sin imagen {len(keys-set(IMG))} de {len(keys)} claves")
