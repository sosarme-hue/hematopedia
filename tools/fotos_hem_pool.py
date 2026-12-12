"""Búsquedas amplias en la API de Wikimedia Commons (50 resultados por petición, con licencia y autor)
para reunir candidatas para muchas fichas a la vez. Respeta el retry-after de la API.
Escribe tools/fotos_hem_pool.json: archivo -> metadatos. Uso: python3 tools/fotos_hem_pool.py consulta1 consulta2 ..."""
import json, os, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos_hem_buscar_lib.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, "tools", "fotos_hem_pool.json")
pool = json.load(open(OUT)) if os.path.exists(OUT) else {"_hechas": []}
for q in sys.argv[1:]:
    if q in pool["_hechas"]: continue
    if q.startswith("titles:"):
        d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", titles=q[7:], redirects=1)))
    else:
        d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=50)))
    n = 0
    for c in b.parse(d):
        if c["file"] not in pool:
            c["q"] = q; pool[c["file"]] = c; n += 1
    if d: pool["_hechas"].append(q)
    print(q, "->", n, "nuevas; total", len(pool) - 1, flush=True)
    json.dump(pool, open(OUT, "w"), ensure_ascii=False, indent=0)
