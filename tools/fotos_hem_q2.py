"""Segunda tanda: busca en la API de Commons las consultas de tools/fotos_hem_q2.txt (clave|consulta|consulta)
y añade los resultados a tools/fotos_hem_pool.json (archivo -> metadatos) y tools/fotos_hem_cand2.json (clave -> archivos).
Guarda tras cada consulta. Uso: python3 tools/fotos_hem_q2.py"""
import json, os, urllib.parse, importlib.util
T = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("b", os.path.join(T, "fotos_hem_buscar_lib.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
b.DELAY[0] = 1.5
PO, CO = os.path.join(T, "fotos_hem_pool.json"), os.path.join(T, "fotos_hem_cand2.json")
pool = json.load(open(PO)); cand = json.load(open(CO)) if os.path.exists(CO) else {}
for l in open(os.path.join(T, "fotos_hem_q2.txt"), encoding="utf-8"):
    l = l.strip()
    if not l or l.startswith("#"): continue
    k, *qs = l.split("|")
    qs = [q for q in qs if q not in cand.get("_hechas", [])]
    if not qs: continue
    for q in [" OR ".join(qs)]:
        d = b.get(b.API + urllib.parse.urlencode(dict(b.II, action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=20)))
        fs = []
        for c in b.parse(d):
            pool.setdefault(c["file"], dict(c, q=q)); fs.append(c["file"])
        cand.setdefault(k, []); cand[k] += [f for f in fs if f not in cand[k]]
        if d: cand.setdefault("_hechas", []).extend(q.split(" OR "))
        print(k, q, len(fs), flush=True)
        json.dump(cand, open(CO, "w"), ensure_ascii=False, indent=0)
    json.dump(pool, open(PO, "w"), ensure_ascii=False, indent=0)
