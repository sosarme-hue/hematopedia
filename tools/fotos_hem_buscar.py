"""Busca candidatas en Wikimedia Commons (API) para cada clave de tools/fotos_hem_consultas.py.
Escribe tools/fotos_hem_cand.json: clave -> lista de candidatas con licencia libre (sin descargar imágenes).
Uso: python3 tools/fotos_hem_buscar.py [clave ...]"""
import json, os, re, sys, time, html, urllib.parse, urllib.request
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "tools"))
from fotos_hem_consultas import Q
UA = "HematopediaImages/1.0 (https://hematopedia.com/; static encyclopedia)"
OUT = os.path.join(R, "tools", "fotos_hem_cand.json")
FREE = re.compile(r"^(public domain|pd|cc0|cc[- ]by(-sa)?( \d\.\d)?|cc by(-sa)? [\d.]+.*|no restrictions|copyrighted free use)", re.I)

DELAY = [4.0]
def get(url):
    for i in range(40):
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()
            time.sleep(DELAY[0]); DELAY[0] = max(3.0, DELAY[0] * 0.95); return json.loads(d)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                ra = int(e.headers.get("retry-after") or 10); print("429", time.strftime("%H:%M:%S"), ra, round(DELAY[0]), flush=True)
                DELAY[0] = min(30.0, DELAY[0] * 1.3); time.sleep(ra + DELAY[0])
            else:
                time.sleep(5)
        except Exception:
            time.sleep(5)
    print("FALLO", url[:120], flush=True); return {}

def strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()

def parse(d):
    out = []
    pages = sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    for p in pages:
        ii = (p.get("imageinfo") or [None])[0]
        if not ii: continue
        m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value", ""))
        if not FREE.match(lic) or "nc" in lic.lower() or "-nd" in lic.lower(): continue
        if ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff"): continue
        if ii.get("width", 0) < 500: continue
        out.append({"file": p["title"][5:], "thumb": ii.get("thumburl") or ii["url"], "url": ii["url"],
                    "w": ii.get("thumbwidth") or ii["width"], "h": ii.get("thumbheight") or ii["height"], "ow": ii["width"],
                    "artist": strip(m.get("Artist", {}).get("value", ""))[:200], "license": lic,
                    "license_url": strip(m.get("LicenseUrl", {}).get("value", "")), "page": ii.get("descriptionurl"),
                    "desc": strip(m.get("ImageDescription", {}).get("value", ""))[:300]})
    return out

II = {"prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1280, "format": "json"}
API = "https://commons.wikimedia.org/w/api.php?"
cand = json.load(open(OUT)) if os.path.exists(OUT) else {}
keys = sys.argv[1:] or [k for k in Q if k not in cand]
for k in keys:
    res, seen = [], set()
    qs = Q[k] if os.environ.get("TODAS") else [q for q in Q[k] if q.startswith("File:")] + [q for q in Q[k] if not q.startswith("File:")][:1]
    for q in qs:
        if q.startswith("File:"):
            d = get(API + urllib.parse.urlencode(dict(II, action="query", titles=q, redirects=1)))
        else:
            d = get(API + urllib.parse.urlencode(dict(II, action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=int(os.environ.get("LIM", "12")))))
        for c in parse(d):
            if c["file"] not in seen:
                seen.add(c["file"]); c["q"] = q; res.append(c)
    cand[k] = res
    print(k, len(res), flush=True)
    json.dump(cand, open(OUT, "w"), ensure_ascii=False, indent=0)
