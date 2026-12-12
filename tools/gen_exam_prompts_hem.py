import os
R="/home/user/hematopedia"
rows=[l.rstrip("\n").split("|") for l in open(f"{R}/CATALOGO.txt") if "|" in l and not l.startswith("#")]
rows=[r for r in rows if os.path.exists(f"{R}/src/es/{r[0]}/{r[2]}-{r[3]}.md")]
def cat(r):
    s,g=r[0],r[7]
    if s=="enfermedades":
        return "citopenias" if g in("Citopenias y fallo medular","Leucocitos, bazo e histiocitos") else "anemias"
    if s=="hemostasia":
        if g=="Plaquetas y microangiopatías": return "plaquetas"
        if g=="Trastornos hemorrágicos": return "hemorragicos"
        if g=="Hemostasia en situaciones especiales": return "hemorragicos" if any(k in r[3] for k in("hemorragia","sangrado","coagulopatia","hemostasia","coagulacion-intra")) else "trombosis"
        return "trombosis"
    if s=="oncologia":
        return "linfomas-mieloma" if g in("Linfomas","Células plasmáticas y proteínas") else "leucemias"
    if s=="transfusion-y-trasplante": return "transfusion-trasplante"
    if s in("la-sangre","sintomas","urgencias"): return "sangre-sintomas-urgencias"
    if s in("pruebas","tratamientos","farmacos"): return "pruebas-tratamientos-farmacos"
    return "guias-historia"
os.makedirs(f"{R}/tools/prompts-exam",exist_ok=True)
N=20
for k in range(N):
    lote=k//4+1; part=k%4+1
    mine=rows[k::N]
    lines="\n".join(f"- src/es/{r[0]}/{r[2]}-{r[3]}.md  → ref `{r[0]}/{r[3]}/`  → cat `{cat(r)}`  ({r[5]})" for r in mine)
    p=f"""Encargo: escribir 50 preguntas tipo test bilingües (ES/EN) para el examen nº {lote} de Hematopedia (parte {part} de 4). Lee primero {R}/tools/prompt-exam-hem.txt (formato y reglas) y síguelo al pie de la letra.

Escribe el resultado en {R}/tools/exam/out/lote{lote}/q{part}.txt (crea la carpeta si no existe).

Fichas que te tocan (léelas enteras; las preguntas salen de su contenido):
{lines}

Reparto: unas 2-3 preguntas por ficha hasta llegar exactamente a 50; da prioridad (3 preguntas) a las fichas de hemostasia, coagulación, trombosis y anticoagulación, que Alex considera el área principal. De las 50, exactamente 10 deben ser de laboratorio y enfermería (nivel `lab`, con la cat indicada para la ficha): preanalítica y tubos, interpretación del hemograma, frotis y coagulación, control del INR, administración de heparina, cuidados de catéteres, seguridad transfusional, educación del paciente, sacadas de estas mismas fichas. Las otras 40 llevan nivel `est`. Al menos 15 con caso clínico breve.
Comprueba con: cd {R} && python3 tools/examenes/parse.py tools/exam/out/lote{lote} dist
(ignora avisos de los archivos q*.txt de compañeros). No toques ningún otro archivo, no ejecutes build.py ni uses /mnt/project-files. Responde en 2 líneas: archivo escrito, número de preguntas y si parse.py da avisos.
"""
    open(f"{R}/tools/prompts-exam/{k+1:02d}.txt","w").write(p)
print(len(rows),"fichas")
