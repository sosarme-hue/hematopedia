"""Hematopedia · páginas especiales: portada, páginas del proyecto, buscador, blog y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    """Filas de CATALOGO.txt: sección ES | sección EN | nº | slug ES | slug EN | título ES | título EN | grupo ES | grupo EN | img."""
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["pages_dir"](lang), slug + ".md")):
            g["simple_page"](lang, slug, search)
    blog(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/index.html" if es_ else "en/search/index.html"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Hematopedia" if es_ else "Search Hematopedia") + '</h1>'
            '<p class="lead">' + ("Escribe un síntoma, una enfermedad, una prueba, un tratamiento o una sigla (TVP, INR, PTI, LMA…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a symptom, a condition, a test, a treatment or an abbreviation (DVT, INR, ITP, AML…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Hematopedia" if es_ else "Search Hematopedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


# ---------- Portada (sobre el diseño de Alex: /home/user/hemato-material/Hematopedia_Home_ES_EN.html, con la lámina de la sangre y el atlas) ----------
# Áreas de la portada y los grupos del catálogo que muestran como tarjetas («sección|grupo ES»)
AREAS = {
    "sangre": ["enfermedades|Anemias y metabolismo del hierro", "enfermedades|Hemólisis y hemoglobinopatías", "enfermedades|Citopenias y fallo medular",
               "enfermedades|Leucocitos, bazo e histiocitos", "sintomas|Señales de la sangre", "sintomas|Resultados del análisis"],
    "hemostasia": ["hemostasia|Plaquetas y microangiopatías", "hemostasia|Trastornos hemorrágicos", "hemostasia|Trombosis y trombofilia",
                   "hemostasia|Hemostasia en situaciones especiales"],
    "oncologia": ["oncologia|Leucemias y precursores", "oncologia|Linfomas", "oncologia|Células plasmáticas y proteínas",
                  "oncologia|Neoplasias mieloides y mastocitos", "oncologia|Clasificación y vida con un cáncer de la sangre"],
    "transversal": ["transfusion-y-trasplante|Hemoterapia y transfusión", "transfusion-y-trasplante|Trasplante y terapia celular",
                    "transfusion-y-trasplante|Infancia, embarazo y cuidados", "la-sangre|Salud y prevención"],
}
# Descripción y, si hace falta, título propio de cada tarjeta: «sección|grupo» -> (desc ES, desc EN[, título ES, título EN])
GROUP_DESC = {
    "enfermedades|Anemias y metabolismo del hierro": ("Falta de hierro, de vitamina B12 o de folato, anemia de la inflamación y del riñón, y el exceso de hierro.", "Iron, vitamin B12 or folate deficiency, anaemia of inflammation and kidney disease, and iron overload."),
    "enfermedades|Hemólisis y hemoglobinopatías": ("Cuando los hematíes se destruyen antes de tiempo: causas autoinmunes, enzimas, membrana, drepanocitosis y talasemias.", "When red cells are destroyed too early: autoimmune causes, enzymes, membrane, sickle cell disease and thalassaemias."),
    "enfermedades|Citopenias y fallo medular": ("Aplasia, neutropenias y síndromes de fallo medular congénitos y adquiridos.", "Aplastic anaemia, neutropenias and inherited and acquired bone marrow failure."),
    "enfermedades|Leucocitos, bazo e histiocitos": ("Leucocitos altos o bajos, eosinofilia, bazo grande o ausente, histiocitosis y eritrocitosis.", "High or low white cells, eosinophilia, an enlarged or absent spleen, histiocytoses and erythrocytosis."),
    "sintomas|Señales de la sangre": ("Cansancio, moratones, sangrado, ganglios, fiebre o una pierna hinchada: qué pueden significar y cuándo consultar.", "Tiredness, bruising, bleeding, lymph nodes, fever or a swollen leg: what they may mean and when to seek care.",
                                     "Síntomas", "Symptoms"),
    "sintomas|Resultados del análisis": ("Un valor fuera de rango no es un diagnóstico: cómo se interpreta en contexto y qué se hace después.", "An out-of-range value is not a diagnosis: how it is read in context and what happens next.",
                                         "Resultados del análisis", "Blood test results"),
    "hemostasia|Plaquetas y microangiopatías": ("Trombocitopenias, trastornos de la función plaquetaria, PTT, SHU y trombocitopenia por heparina.", "Thrombocytopenias, platelet function disorders, TTP, HUS and heparin-induced thrombocytopenia."),
    "hemostasia|Trastornos hemorrágicos": ("Hemofilia A y B, enfermedad de von Willebrand, déficits de factores raros y cómo se estudia a quien sangra.", "Haemophilia A and B, von Willebrand disease, rare factor deficiencies and how bleeding is investigated."),
    "hemostasia|Trombosis y trombofilia": ("Trombosis venosa profunda, embolia pulmonar, localizaciones inusuales, síndrome antifosfolípido y trombofilias.", "Deep vein thrombosis, pulmonary embolism, unusual sites, antiphospholipid syndrome and thrombophilias."),
    "hemostasia|Hemostasia en situaciones especiales": ("CID, hemorragia masiva y obstétrica, cirugía, embarazo, hígado y riñón.", "DIC, major and obstetric haemorrhage, surgery, pregnancy, liver and kidney disease."),
    "hemostasia|Anticoagulación en la práctica": ("Vivir con anticoagulantes: INR, anticoagulantes directos, cirugía, duración y sangrado.", "Living with anticoagulants: INR, direct anticoagulants, surgery, duration and bleeding."),
    "oncologia|Leucemias y precursores": ("Leucemias agudas y crónicas, en adultos y en la infancia, y sus condiciones precursoras.", "Acute and chronic leukaemias, in adults and children, and their precursor conditions."),
    "oncologia|Linfomas": ("Linfoma de Hodgkin y linfomas no Hodgkin B y T, por familias.", "Hodgkin lymphoma and B- and T-cell non-Hodgkin lymphomas, by family."),
    "oncologia|Células plasmáticas y proteínas": ("Gammapatías monoclonales, mieloma múltiple, amiloidosis AL y Waldenström.", "Monoclonal gammopathies, multiple myeloma, AL amyloidosis and Waldenström's."),
    "oncologia|Neoplasias mieloides y mastocitos": ("Síndromes mielodisplásicos, neoplasias mieloproliferativas, mastocitosis y hematopoyesis clonal.", "Myelodysplastic neoplasms, myeloproliferative neoplasms, mastocytosis and clonal haematopoiesis."),
    "oncologia|Clasificación y vida con un cáncer de la sangre": ("Cómo se clasifican (OMS e ICC), cómo se estadifican y cómo se vive con ellos.", "How they are classified (WHO and ICC), staged and lived with."),
    "transfusion-y-trasplante|Hemoterapia y transfusión": ("Donación, grupos y compatibilidad, componentes, reacciones y gestión de la sangre del paciente.", "Donation, blood groups and compatibility, components, reactions and patient blood management."),
    "transfusion-y-trasplante|Trasplante y terapia celular": ("Trasplante autólogo y alogénico, CAR-T, enfermedad injerto contra receptor y efectos tardíos.", "Autologous and allogeneic transplant, CAR-T, graft-versus-host disease and late effects."),
    "transfusion-y-trasplante|Infancia, embarazo y cuidados": ("Hematología pediátrica y del embarazo, fragilidad, fertilidad, genética, enfermería y cuidados paliativos.", "Paediatric and pregnancy haematology, frailty, fertility, genetics, nursing and palliative care."),
    "la-sangre|Salud y prevención": ("Alimentación, prevención de la anemia y de la trombosis, donación y vida sin bazo.", "Diet, preventing anaemia and thrombosis, donation and living without a spleen.", "Salud y prevención", "Health and prevention"),
}
SOURCES = [("ASH · Clinical Practice Guidelines", "Guías de práctica clínica de la Sociedad Americana de Hematología: trombosis, PTI, von Willebrand, drepanocitosis…", "American Society of Hematology guidelines: thrombosis, ITP, von Willebrand disease, sickle cell disease…", "https://www.hematology.org/education/clinicians/guidelines-and-quality-care/clinical-practice-guidelines"),
           ("SEHH", "Sociedad Española de Hematología y Hemoterapia.", "Spanish Society of Haematology and Haemotherapy.", "https://www.sehh.es/"),
           ("SETH", "Sociedad Española de Trombosis y Hemostasia.", "Spanish Society of Thrombosis and Haemostasis.", "https://www.seth.es/"),
           ("ISTH", "Sociedad Internacional de Trombosis y Hemostasia: guías y definiciones de hemorragia y trombosis.", "International Society on Thrombosis and Haemostasis: guidance and definitions for bleeding and thrombosis.", "https://www.isth.org/"),
           ("WFH · Guidelines", "Guías de la Federación Mundial de Hemofilia sobre hemofilia y enfermedad de von Willebrand.", "World Federation of Hemophilia guidelines on haemophilia and von Willebrand disease.", "https://wfh.org/"),
           ("BSH · Guidelines", "Guías de la Sociedad Británica de Hematología.", "British Society for Haematology guidelines.", "https://b-s-h.org.uk/guidelines"),
           ("EHA", "Asociación Europea de Hematología: guías y formación.", "European Hematology Association: guidelines and education.", "https://ehaweb.org/"),
           ("EBMT", "Sociedad Europea de Trasplante de Sangre y Médula: trasplante y terapia celular.", "European Society for Blood and Marrow Transplantation: transplant and cell therapy.", "https://www.ebmt.org/")]
NET = [("Medpedia", "https://medpedia.net/"), ("Atención Primaria", "https://atencionprimaria.org/"), ("Cardiolopedia", "https://cardiolopedia.com/"), ("Dermatolopedia", "https://dermatolopedia.org/"), ("Enfermeria.si", "https://enfermeria.si/"),
       ("Epidemiopedia", "https://epidemiopedia.com/"), ("Farmacos.ai", "https://farmacos.ai/"), ("Gastroenteropedia", "https://gastroenteropedia.com/"), ("Geneticapedia", "https://geneticapedia.com/"), ("Gynecolopedia", "https://gynecolopedia.com/"),
       ("Hormonapedia", "https://hormonapedia.com/"), ("Medicapedia", "https://medicapedia.org/"), ("Microbiolopedia", "https://microbiolopedia.com/"), ("Neurolopedia", "https://neurolopedia.com/"), ("Oculopedia", "https://oculopedia.com/"),
       ("Oncolopedia", "https://oncolopedia.com/"), ("Oralpedia", "https://oralpedia.org/"), ("Orlpedia", "https://orlpedia.com/"), ("Pediatripedia", "https://pediatripedia.com/"), ("Psycholopedia", "https://psycholopedia.com/"),
       ("Pulmonopedia", "https://pulmonopedia.com/"), ("Rheumatopedia", "https://rheumatopedia.com/"), ("Uronephropedia", "https://uronephropedia.com/")]
# Láminas propias (tools/ilustraciones/gen_laminas.py): (archivo, título ES, título EN, texto ES, texto EN, ficha)
PLATES = [("hemostasia", "La hemostasia en cuatro fases", "Haemostasis in four stages", "Vasoconstricción, tapón plaquetario, coágulo de fibrina y fibrinólisis: cómo se detiene una hemorragia.", "Vasoconstriction, platelet plug, fibrin clot and fibrinolysis: how bleeding stops.", "la-sangre/como-se-detiene-una-hemorragia-la-hemostasia"),
          ("cascada", "La cascada de la coagulación", "The coagulation cascade", "Vías extrínseca, intrínseca y común, la trombina, los inhibidores naturales, la fibrinólisis y qué miden el TP y el TTPa.", "Extrinsic, intrinsic and common pathways, thrombin, natural inhibitors, fibrinolysis and what the PT and aPTT measure.", "la-sangre/la-cascada-de-la-coagulacion-y-la-fibrinolisis"),
          ("hematopoyesis", "La hematopoyesis", "Haematopoiesis", "De la célula madre de la médula ósea a los hematíes, las plaquetas y los leucocitos.", "From the bone marrow stem cell to red cells, platelets and white cells.", "la-sangre/la-medula-osea-y-la-hematopoyesis")]


def img_file(base):
    """Archivo real de assets/img/<base>.<ext> (svg, png, jpg o webp) o None: el build no falla si aún no está."""
    for ext in ("svg", "png", "jpg", "webp"):
        if os.path.exists(os.path.join(ROOT, "assets", "img", f"{base}.{ext}")):
            return f"{base}.{ext}"
    return None


def img_wh(fn, default=None):
    if not fn:
        return default
    fp = os.path.join(ROOT, "assets", "img", fn)
    try:
        if fn.endswith(".svg"):
            head = open(fp, encoding="utf-8").read(4000)
            m = re.search(r'viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)', head)
            return (round(float(m.group(1))), round(float(m.group(2)))) if m else default
        from PIL import Image
        with Image.open(fp) as im:
            return im.size
    except Exception:
        return default


def home(lang, g, allsec):
    E = g["esc"]
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    path = "" if es else "en/"
    r = "./" if es else "../"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    ES_ITEMS = {sec: {i["slug"] for i in its} for sec, its in g["ALLSEC_ES"].items()}
    cat = catalogo()
    row_of = {(row[0], row[3]): row for row in cat}
    count = lambda sec: sum(1 for row in cat if row[0] == sec)
    from urllib.parse import quote

    def link(ses, slug):
        """(url relativa desde la portada, solo en español) o (None, False) si la ficha aún no está publicada."""
        es_ok = slug in ES_ITEMS.get(ses, set())
        if es:
            return (f"{ses}/{slug}/", False) if es_ok else (None, False)
        en = g["PAIR"].get(f"{ses}/{slug}/")
        if en and en.split("/")[0] in g["avail"]("en"):
            return en, False
        return (f"../{ses}/{slug}/", True) if es_ok else (None, False)

    S_MENU = {a[0]: b[2] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}
    S_SHORT = {a[0]: b[1] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}

    def sec_url(ses):
        """Índice de la sección; si aún no tiene fichas, el buscador con su nombre (nunca un enlace roto)."""
        if es and ses in g["avail"]("es"):
            return f"{ses}/"
        if not es and S_EN[ses] in g["avail"]("en"):
            return f"{S_EN[ses]}/"
        if not es and ses in g["avail"]("es"):
            return f"../{ses}/"
        return ("buscar/?q=" if es else "search/?q=") + quote(S_MENU[ses])

    def row(ref):
        ses, slug = ref.split("/")
        rw = row_of.get((ses, slug))
        if rw is None:
            raise KeyError(f"Portada: {ref} no está en CATALOGO.txt")
        return rw

    def href(ref):
        """Ficha del catálogo («sección/slug»); si aún no está publicada, el buscador con su título."""
        rw = row(ref)
        u, _ = link(rw[0], rw[3])
        return u or ("buscar/?q=" if es else "search/?q=") + quote(rw[5] if es else rw[6])

    def title(ref):
        rw = row(ref)
        return rw[5] if es else rw[6]

    def alink(ref, text=None, cls=""):
        rw = row(ref)
        u, es_only = link(rw[0], rw[3])
        c = f' class="{cls}"' if cls else ""
        t = E(text or title(ref))
        if u:
            return f'<a{c} href="{u}"' + (' hreflang="es"' if es_only else "") + f'>{t}' + (' <small>(ES)</small>' if es_only else "") + '</a>'
        return f'<a{c} href="{href(ref)}">{t}</a>'

    def topic(rw):
        return alink(f"{rw[0]}/{rw[3]}", cls="otopic")

    # ----- cifras calculadas del catálogo -----
    groups = {}
    for rw in cat:
        groups.setdefault(f"{rw[0]}|{rw[7]}", []).append(rw)
    n_all = len(cat)
    n_secs = len(g["SECTIONS"]["es"])
    n_enf, n_hem, n_onc, n_tx, n_pru, n_tra, n_far, n_urg, n_san, n_his, n_per = (count(s) for s in (
        "enfermedades", "hemostasia", "oncologia", "transfusion-y-trasplante", "pruebas", "tratamientos", "farmacos", "urgencias", "la-sangre", "historia", "personajes"))
    n_area = {a: sum(len(groups[k]) for k in ks) for a, ks in AREAS.items()}

    def more(ses, n=None):
        return f'<a class="ocardmore" href="{sec_url(ses)}">{L(f"Ver las {n} fichas de {S_SHORT[ses]} →" if n else f"Ver todo {S_SHORT[ses]} →", f"See all {n} articles in {S_SHORT[ses]} →" if n else f"See all of {S_SHORT[ses]} →")}</a>'

    def card(key):
        """Tarjeta de un grupo: título, descripción y número de fichas; toda la tarjeta lleva a la sección."""
        rows = groups[key]
        ses, ge = key.split("|")
        d = GROUP_DESC.get(key, ("", ""))
        h = L(d[2], d[3]) if len(d) > 2 else L(ge, rows[0][8])
        return (f'<a class="ocard ocardlink" href="{sec_url(ses)}"><div class="ocardtop"><span class="otag">{E(S_MENU[ses])}</span><span class="ocnt">{len(rows)} {L("fichas", "articles")}</span></div>'
                f'<h3>{E(h)}</h3><p>{E(L(d[0], d[1]))}</p></a>')

    def picks(keys, k=6):
        """Fichas representativas: la primera de cada grupo, luego la segunda… hasta k."""
        out, i = [], 0
        while len(out) < k and any(i < len(groups[x]) for x in keys):
            for x in keys:
                if i < len(groups[x]) and len(out) < k:
                    out.append(groups[x][i])
            i += 1
        return f'<h3 class="osub">{L("Fichas destacadas", "Featured articles")}</h3><div class="otopics two">{"".join(topic(rw) for rw in out)}</div>'


    def zoombtn(fn, t, alt, label):
        return f'<button type="button" class="ozoombtn" data-zoom="{r}assets/img/{fn}" data-zoom-title="{E(t)}" data-zoom-alt="{E(alt)}">{label}</button>'

    # ----- héroe con la lámina de portada: la sangre y el coágulo -----
    chips = [("Anemia ferropénica", "Iron deficiency anaemia", "enfermedades/anemia-ferropenica"), ("Trombosis venosa", "Deep vein thrombosis", "hemostasia/trombosis-venosa-profunda"),
             ("Sintrom e INR", "Warfarin and INR", "hemostasia/control-del-sintrom-y-la-warfarina-el-inr"), ("Hemofilia", "Haemophilia", "hemostasia/hemofilia-a"),
             ("Leucemia", "Leukaemia", "oncologia/cancer-de-la-sangre-vision-general")]
    chips_h = "".join(f'<a href="{href(ref)}">{E(L(a, b))}</a>' for a, b, ref in chips)
    PARTS = [("Glóbulos rojos y hemoglobina", "Red cells and haemoglobin", "la-sangre/los-globulos-rojos-y-la-hemoglobina"),
             ("Glóbulos blancos y defensa", "White cells and defence", "la-sangre/los-globulos-blancos-y-la-defensa-del-organismo"),
             ("Plaquetas", "Platelets", "la-sangre/las-plaquetas"),
             ("Plasma y proteínas", "Plasma and proteins", "la-sangre/el-plasma-y-las-proteinas-de-la-sangre"),
             ("Coágulo y hemostasia", "Clot and haemostasis", "la-sangre/como-se-detiene-una-hemorragia-la-hemostasia"),
             ("Médula ósea", "Bone marrow", "la-sangre/la-medula-osea-y-la-hematopoyesis")]
    legend = "".join(f'<li>{alink(ref, L(a, b))}</li>' for a, b, ref in PARTS)
    cover = img_file(f"lamina-sangre-{lang}")
    cover_alt = L("Lámina de un vaso sanguíneo abierto: plasma, glóbulos rojos, neutrófilo, linfocito, monocito y plaquetas en reposo; en una lesión de la pared, plaquetas activadas y una red de fibrina atrapan glóbulos rojos y forman el coágulo. Al lado, un tubo de sangre centrifugada con plasma (55 %), capa de leucocitos y plaquetas (<1 %) y hematíes (45 %).",
                  "Plate of an opened blood vessel: plasma, red cells, a neutrophil, a lymphocyte, a monocyte and resting platelets; at an injury in the wall, activated platelets and a fibrin mesh trap red cells to form the clot. Beside it, a centrifuged blood tube with plasma (55%), white cells and platelets (<1%) and red cells (45%).")
    zoom_t = L("La sangre: componentes y coágulo", "Blood: components and clot")
    if cover:
        w, h = img_wh(cover, (1200, 760))
        cov_img = (f'<div class="oear-bg"><a href="{href("la-sangre/que-es-la-sangre-composicion-y-funciones")}"><img src="{r}assets/img/{cover}" width="{w}" height="{h}" alt="{E(cover_alt)}" fetchpriority="high" decoding="async"></a>'
                   f'<div class="oear-ctl"><button type="button" data-zoom="{r}assets/img/{cover}" data-zoom-title="{E(zoom_t)}" data-zoom-alt="{E(cover_alt)}">{L("Ampliar lámina", "Enlarge plate")}</button></div></div>')
    else:
        cov_img = ""
    fig = (f'<figure class="oear{"" if cover else " noimg"}">{cov_img}'
           f'<figcaption><span class="eyebrow">{L("Lámina de portada · La sangre", "Cover plate · Blood")}</span><strong>{L("Un tejido líquido que nunca se detiene.", "A liquid tissue that never stops.")}</strong>'
           f'<p>{L("Unos cinco litros en un adulto: plasma con proteínas y factores de la coagulación, hematíes que llevan el oxígeno, leucocitos que defienden y plaquetas que, junto con la fibrina, cierran una herida en minutos.", "About five litres in an adult: plasma carrying proteins and clotting factors, red cells that carry oxygen, white cells that defend and platelets that, together with fibrin, seal a wound within minutes.")}</p>'
           f'<p class="olegh">{L("Partes de la sangre", "Parts of the blood")}</p><ol class="oear-legend">{legend}</ol>'
           f'<p class="ocredit">{L("Ilustración: Hematopedia", "Illustration: Hematopedia")}</p></figcaption></figure>')
    stats = [(str(n_all), L(f"fichas temáticas en {n_secs} secciones, cada una en español y en inglés", f"topic articles in {n_secs} sections, each in Spanish and English")),
             (str(n_hem), L("fichas de hemostasia, trombosis y anticoagulación", "articles on haemostasis, thrombosis and anticoagulation")),
             (str(n_onc), L("fichas de leucemias, linfomas y mieloma", "articles on leukaemia, lymphoma and myeloma")),
             (f"{n_pru} + {n_tra}", L("pruebas y tratamientos", "tests and treatments"))]
    stats_h = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    hero = (f'<section class="ohero" id="inicio"><div class="wrap"><div class="ohero-grid"><div><p class="eyebrow">{L("Hematología · Hemoterapia · Terapia celular", "Haematology · Transfusion medicine · Cell therapy")}</p>'
            f'<h1>{L("Comprender la sangre.<br><em>Conectar el conocimiento.</em>", "Understand blood.<br><em>Connect the knowledge.</em>")}</h1>'
            f'<p class="olead">{L("Una mirada integral a la hematología: desde las anemias y la coagulación hasta las neoplasias hematológicas, la transfusión y las terapias celulares. Para profesionales, estudiantes y personas que quieren comprender su salud, con fuentes científicas citadas.", "A comprehensive view of haematology: from anaemia and coagulation to blood cancers, transfusion and cell therapies. For professionals, students and anyone seeking to understand their health, with cited scientific sources.")}</p>'
            f'<form class="search" id="hero-search" role="search"><label class="olabel" for="hero-q">{L("¿Qué quieres comprender?", "What would you like to understand?")}</label>'
            f'<div class="osearch"><input id="hero-q" type="search" placeholder="{L("Buscar una enfermedad, una prueba o un tratamiento…", "Search for a condition, test or treatment…")}" autocomplete="off"><button type="submit">{L("Buscar", "Search")}</button></div></form>'
            f'<div class="oroutes3"><a href="{sec_url("pruebas")}"><b>{L("Entender un resultado del análisis", "Understand a blood test result")}</b><span>{L("Hemograma, ferritina, INR, dímero D… qué mide cada prueba", "Blood count, ferritin, INR, D-dimer… what each test measures")}</span></a>'
            f'<a href="{"temas/" if es else "topics/"}"><b>{L("Consultar una enfermedad o tratamiento", "Look up a condition or treatment")}</b><span>{L("Todos los temas de la A a la Z", "Every topic from A to Z")}</span></a>'
            f'<a href="{"examenes/" if es else "exams/"}"><b>{L("Practicar preguntas de hematología", "Practise haematology questions")}</b><span>{L("Tipo test con explicación y la ficha para repasar", "Multiple choice with explanations and the article to revise")}</span></a></div>'
            f'<div class="ochips">{chips_h}</div>'
            f'<div class="oa11y" role="group" aria-label="{L("Lectura accesible", "Accessible reading")}"><span class="oa11y-t"><b aria-hidden="true">Aa</b> {L("Lectura accesible", "Accessible reading")}</span>'
            f'<button type="button" data-a11y="fs-" aria-label="{L("Reducir el texto", "Smaller text")}">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+" aria-label="{L("Aumentar el texto", "Larger text")}">A+</button>'
            f'<button type="button" data-a11y="hc" aria-pressed="false">{L("Alto contraste", "High contrast")}</button><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animaciones", "Stop animations")}</button></div>'
            f'<p class="onote">{L("Información para comprender y decidir con tu profesional. No interpreta tus análisis ni diagnostica: no cambies ni suspendas un anticoagulante por lo que leas aquí.", "Information to support understanding and shared decisions. It does not interpret your blood tests or diagnose: never change or stop an anticoagulant because of something you read here.")}</p></div>'
            f'{fig}</div><div class="ostats">{stats_h}</div></div></section>')

    # ----- tres portales (H, C, O) -----
    PORT = [("ear", "H", L("Hematología no oncológica", "Non-malignant haematology"), L("Enfermedades<br>de la sangre", "Blood<br>disorders"), L("Anemias, hemólisis, citopenias y fallo medular.", "Anaemia, haemolysis, cytopenias and bone marrow failure."), L("Explorar enfermedades de la sangre", "Explore blood disorders"), "#sangre", L(f"{n_enf} fichas de enfermedades y {count('sintomas')} de síntomas", f"{n_enf} condition and {count('sintomas')} symptom articles")),
            ("nose", "C", L("Hemostasia", "Haemostasis"), L("Coagulación<br>y trombosis", "Coagulation<br>and thrombosis"), L("Plaquetas, trastornos hemorrágicos, enfermedad tromboembólica y anticoagulación.", "Platelets, bleeding disorders, venous thromboembolism and anticoagulation."), L("Explorar hemostasia", "Explore haemostasis"), "#hemostasia", L(f"{n_hem} fichas", f"{n_hem} articles")),
            ("throat", "O", L("Hematología oncológica", "Haematological oncology"), L("Neoplasias<br>hematológicas", "Blood<br>cancers"), L("Leucemias, linfomas, mieloma y neoplasias mieloides.", "Leukaemia, lymphoma, myeloma and myeloid neoplasms."), L("Explorar hematología oncológica", "Explore blood cancers"), "#oncologia", L(f"{n_onc} fichas", f"{n_onc} articles"))]
    portals = '<div class="wrap"><div class="oportals">' + "".join(
        f'<a class="oportal {c}" href="{u}" data-letter="{lt}"><div><span class="eyebrow">{ey}</span><h2>{h}</h2><p>{p}</p></div><strong>{s} · {n}</strong></a>' for c, lt, ey, h, p, s, u, n in PORT) + '</div>'
    alert = (f'<div class="oalert" id="urgente"><strong>{L("Un resultado analítico necesita contexto clínico.", "A laboratory result needs clinical context.")}</strong>'
             f'<p>{L("Esta web no interpreta resultados ni genera diagnósticos: la valoración depende de la historia clínica, la exploración, las unidades y los intervalos de referencia de cada laboratorio. Son urgencias, en cambio, la fiebre durante una quimioterapia, un sangrado que no cede en quien toma anticoagulantes o tiene hemofilia, una pierna hinchada con falta de aire o dolor en el pecho y los puntos rojos en la piel con sangrado o confusión: llama al 112.", "This site does not interpret results or make diagnoses: assessment depends on the clinical history, the examination, and each laboratory’s units and reference ranges. These, however, are emergencies: fever during chemotherapy, bleeding that will not stop in someone taking anticoagulants or with haemophilia, a swollen leg with breathlessness or chest pain, and pinpoint red spots on the skin with bleeding or confusion: call 112 in Europe or your local emergency number.")}</p>'
             f'<p class="olinks">{alink("urgencias/fiebre-en-el-paciente-con-neutropenia")} · {alink("urgencias/sangrado-en-una-persona-anticoagulada")} · {alink("urgencias/sospecha-de-trombosis-venosa-profunda-o-embolia-pulmonar")} · '
             f'<a href="{sec_url("urgencias")}">{L(f"Las {n_urg} urgencias →", f"All {n_urg} emergencies →")}</a></p></div></div>')

    # ----- atlas en tres láminas -----
    plates_h = ""
    for part, ta, tb, da, db, ref in PLATES:
        fn = img_file(f"lamina-{part}-{lang}")
        t = L(ta, tb)
        alt = L(f"Lámina: {ta.lower()}. {da}", f"Plate: {tb.lower()}. {db}")
        if fn:
            w, h = img_wh(fn, (1200, 900))
            im = (f'<div class="oplate-wrap"><a class="oplate-img" href="{href(ref)}"><img src="{r}assets/img/{fn}" width="{w}" height="{h}" alt="{E(alt)}" loading="lazy" decoding="async"></a>'
                  + zoombtn(fn, t, alt, L("Ampliar lámina", "Enlarge plate")) + '</div>')
        else:
            im = ""
        plates_h += (f'<figure class="oplate{"" if fn else " noimg"}">{im}<figcaption><h3>{alink(ref, t)}</h3><p>{E(L(da, db))}</p>'
                     f'<p class="ocredit">{L("Ilustración: Hematopedia", "Illustration: Hematopedia")}</p></figcaption></figure>')
    laminas = (f'<section class="osec" id="atlas"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Atlas · Cómo funciona la sangre", "Atlas · How blood works")}</p><h2>{L("La sangre en tres láminas.", "Blood in three plates.")}</h2></div>'
               f'<p>{L("Cómo se detiene una hemorragia, cómo se forma el coágulo y de dónde salen las células de la sangre. Pulsa una lámina para leer su ficha o amplíala para verla con detalle.", "How bleeding stops, how a clot forms and where blood cells come from. Select a plate to read its article or enlarge it to see the detail.")}</p></div>'
               f'<div class="oplates">{plates_h}</div><p class="omore"><a href="{sec_url("la-sangre")}">{L(f"Las {n_san} fichas de cómo funciona la sangre →", f"All {n_san} articles on how blood works →")}</a></p></div></section>')
    zoom_dlg = (f'<dialog class="ozoom" id="ozoom-dlg" aria-label="{L("Imagen ampliada", "Enlarged image")}"><div class="ozoom-bar"><span>{E(zoom_t)}</span>'
                f'<a href="#" target="_blank" rel="noopener">{L("Abrir en pestaña nueva", "Open in a new tab")}</a>'
                f'<button type="button" data-close>{L("Cerrar ✕", "Close ✕")}</button></div><img src="" alt=""></dialog>')

    # ----- las áreas -----
    def area(aid, label, h2, intro, foot, how, keys=None):
        ks = keys or AREAS[aid]
        cards = "".join(card(k) for k in ks)
        secs = list(dict.fromkeys(k.split("|")[0] for k in ks))
        foot_h = " · ".join(f'<a href="{sec_url(x)}">{L(f"Las {count(x)} fichas de {S_SHORT[x]} →", f"All {count(x)} {S_SHORT[x]} articles →")}</a>' for x in secs)
        return (f'<section class="osec oarea-{aid}" id="{aid}"><div class="wrap"><div class="ohead"><div><span class="oalabel">{label}</span><h2>{h2}</h2></div><p>{intro}</p></div>'
                f'<div class="ogrid2">{cards}</div>{picks(ks)}<p class="omore">{foot_h}</p></div></section>')
    sangre = area("sangre", L("Serie roja · Serie blanca · Médula ósea", "Red cells · White cells · Bone marrow"), L("Enfermedades de la sangre", "Blood disorders"),
                  L("Anemias, enfermedades hereditarias, alteraciones de los leucocitos y fallo medular, con los síntomas y los resultados del análisis que llevan a consultar. Un hallazgo analítico no es un diagnóstico clínico.", "Anaemias, inherited disorders, white cell abnormalities and bone marrow failure, plus the symptoms and test results that bring people to the clinic. A laboratory finding is not a clinical diagnosis."),
                  [("Hemograma", "Full blood count", "pruebas/hemograma-y-formula-leucocitaria"), ("Frotis de sangre", "Blood film", "pruebas/frotis-de-sangre-periferica"), ("Estudio del hierro", "Iron studies", "pruebas/estudio-del-hierro-y-ferritina"), ("Hierro oral e intravenoso", "Oral and intravenous iron", "tratamientos/hierro-oral-e-intravenoso")],
                  "la-sangre/los-globulos-rojos-y-la-hemoglobina")

    # ----- hemostasia: sección propia y destacada -----
    who = [(L("Hematología", "Haematology"), L("Diagnostica y trata los trastornos hemorrágicos y trombóticos, y dirige las unidades de hemofilia y de trombosis.", "Diagnoses and treats bleeding and clotting disorders and leads haemophilia and thrombosis units.")),
           (L("Laboratorio de hemostasia", "Haemostasis laboratory"), L("TP, TTPa, fibrinógeno, dímero D, factores, von Willebrand y función plaquetaria: la muestra bien tomada cuenta.", "PT, aPTT, fibrinogen, D-dimer, factors, von Willebrand and platelet function: a well-taken sample matters.")),
           (L("Enfermería de anticoagulación", "Anticoagulation nursing"), L("Control del INR, educación, autocontrol y conciliación de la medicación.", "INR monitoring, education, self-testing and medicine reconciliation.")),
           (L("Atención primaria", "Primary care"), L("Sospecha de trombosis, seguimiento de anticoagulados, interacciones y derivación a tiempo.", "Suspected thrombosis, follow-up of anticoagulated patients, interactions and timely referral.")),
           (L("Urgencias y cirugía", "Emergency and surgery"), L("Reversión de anticoagulantes, hemorragia masiva y manejo perioperatorio.", "Anticoagulant reversal, major haemorrhage and perioperative management."))]
    who_h = "".join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in who)
    anti_rows = groups["hemostasia|Anticoagulación en la práctica"]
    basics = [("Cómo se detiene una hemorragia", "How bleeding stops", "la-sangre/como-se-detiene-una-hemorragia-la-hemostasia"), ("La cascada de la coagulación", "The coagulation cascade", "la-sangre/la-cascada-de-la-coagulacion-y-la-fibrinolisis"),
              ("Las plaquetas", "Platelets", "la-sangre/las-plaquetas"), ("TP, INR y TTPa", "PT, INR and aPTT", "pruebas/tiempo-de-protrombina-inr-y-ttpa"), ("Fibrinógeno y dímero D", "Fibrinogen and D-dimer", "pruebas/fibrinogeno-y-dimero-d"),
              ("Cómo se estudia a quien sangra", "Investigating bleeding", "hemostasia/como-se-estudia-a-una-persona-que-sangra")]
    basics_h = "".join(alink(ref, L(a, b), "otopic") for a, b, ref in basics)
    hemo_spot = (f'<section class="osec oaud" id="hemostasia"><div class="wrap oaud-layout"><div><p class="eyebrow">{L("Sección propia · Hemostasia y trombosis", "A section of its own · Haemostasis and thrombosis")}</p>'
                 f'<h2>{L("Ni sangrar de más<br>ni coagular de más.", "Neither bleeding too much<br>nor clotting too much.")}</h2>'
                 f'<p class="olead">{L(f"{n_hem} fichas sobre el equilibrio que mantiene la sangre líquida dentro de los vasos y la convierte en coágulo cuando hace falta: plaquetas, hemofilia y von Willebrand, trombosis venosa y embolia pulmonar, trombofilias, situaciones especiales y la vida diaria con anticoagulantes.", f"{n_hem} articles on the balance that keeps blood fluid inside the vessels and turns it into a clot when needed: platelets, haemophilia and von Willebrand disease, venous thrombosis and pulmonary embolism, thrombophilias, special situations and daily life with anticoagulants.")}</p>'
                 f'<p class="oactions"><a class="obtn primary" href="{sec_url("hemostasia")}">{L("Ir a Hemostasia", "Go to Haemostasis")}</a> <a class="obtn" href="#atlas">{L("Ver las láminas", "See the plates")}</a></p>'
                 f'<h3 class="osub">{L("Para empezar", "Start here")}</h3><div class="otopics two">{basics_h}</div></div>'
                 f'<div><div class="ocard oaudcard"><div class="ocardtop"><span class="otag">{E(S_MENU["hemostasia"])}</span><span class="ocnt">{len(anti_rows)}</span></div><h3>{E(L("Anticoagulación en la práctica", anti_rows[0][8]))}</h3>'
                 f'<p>{E(L(*GROUP_DESC["hemostasia|Anticoagulación en la práctica"]))}</p>'
                 f'<div class="otopics two">{"".join(topic(rw) for rw in anti_rows[:6])}</div>{more("hemostasia", n_hem)}</div><div class="owho">{who_h}</div></div></div></section>')
    hemostasia = area("hemostasia-areas", L("Plaquetas · Hemorragia · Trombosis", "Platelets · Bleeding · Thrombosis"), L("Coagulación y trombosis", "Coagulation and thrombosis"),
                      L("Un área propia para la hemostasia: desde la función plaquetaria y las coagulopatías hasta la enfermedad tromboembólica y las situaciones especiales.", "A dedicated area for haemostasis: from platelet function and coagulopathies to venous thromboembolism and special situations."),
                      [("Estudio de von Willebrand", "Von Willebrand testing", "pruebas/estudio-de-von-willebrand"), ("Trombofilia: cuándo sí y cuándo no", "Thrombophilia testing: when and when not", "pruebas/estudio-de-trombofilia-cuando-si-y-cuando-no"),
                       ("Anticoagulantes directos", "Direct oral anticoagulants", "farmacos/anticoagulantes-orales-directos-apixaban-rivaroxaban-edoxaban-y-dabigatran"), ("Profilaxis en la hemofilia", "Haemophilia prophylaxis", "tratamientos/profilaxis-en-la-hemofilia")],
                      "la-sangre/la-cascada-de-la-coagulacion-y-la-fibrinolisis", AREAS["hemostasia"])
    oncologia = area("oncologia", L("Leucemias · Linfomas · Mieloma", "Leukaemia · Lymphoma · Myeloma"), L("Hematología oncológica", "Haematological oncology"),
                     L("Neoplasias hematológicas y condiciones precursoras, organizadas por familias según las clasificaciones de la OMS y del ICC. Cada ficha sitúa la clasificación y el tratamiento en su fecha.", "Blood cancers and precursor conditions, organised by family according to the WHO and ICC classifications. Each article dates its classification and treatment information."),
                     [("Médula ósea", "Bone marrow biopsy", "pruebas/aspirado-y-biopsia-de-medula-osea"), ("Citometría de flujo", "Flow cytometry", "pruebas/citometria-de-flujo-e-inmunofenotipo"), ("Terapia CAR-T", "CAR-T therapy", "transfusion-y-trasplante/terapia-car-t"), ("Trasplante de progenitores", "Stem cell transplant", "transfusion-y-trasplante/trasplante-de-progenitores-hematopoyeticos-vision-general")],
                     "la-sangre/la-medula-osea-y-la-hematopoyesis")

    # ----- una especialidad conectada (banda oscura) -----
    trans = (f'<section class="osec odark" id="transversal"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Más allá de las tres áreas", "Across the three areas")}</span><h2>{L("Una especialidad<br>conectada.", "A connected<br>specialty.")}</h2></div>'
             f'<p>{L("Transfusión, trasplante, terapia celular y cuidados de soporte conectan las tres áreas. Incluimos infancia, embarazo, consejo genético, prevención y seguimiento de supervivientes.", "Transfusion, transplantation, cell therapy and supportive care connect all three areas. We include childhood, pregnancy, genetic counselling, prevention and survivorship.")}</p></div>'
             f'<div class="ogrid2">{"".join(card(k) for k in AREAS["transversal"])}</div></div></section>')

    # ----- exámenes de Medpedia -----
    ex_ok = ("examenes" if es else "exams") in g["avail"](lang)
    free = f'<a class="obtn mpfree" href="{"examenes/" if es else "exams/"}">{L("Probar 5 preguntas gratis", "Try 5 free questions")}</a>' if ex_ok else ""
    mp_p = (L("Prueba gratis 5 preguntas aquí. ", "Try 5 free questions here. ") if ex_ok else "") + L(
        "En Medpedia tienes 5 exámenes completos de hematología, de 200 preguntas cada uno, vinculados a las fichas de Hematopedia: la explicación de cada respuesta, la ficha para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
        "Medpedia has 5 full haematology exams, 200 questions each, linked to Hematopedia’s articles: an explanation for every answer, the article to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.")
    aprender = (f'<section class="ompfull" id="aprender"><div class="wrap ompband"><p class="eyebrow">{L("Aprende haciendo exámenes · Medpedia", "Learn by doing exams · Medpedia")}</p><h2>{L("Estudia hematología con 1.000 preguntas tipo test", "Study haematology with 1,000 multiple-choice questions")}</h2>'
                f'<p>{E(mp_p)}</p><p class="ompbtns">{free}<a class="obtn mpgo" href="https://medpedia.net/cuenta/?banco=hematologia" target="_blank" rel="noopener">{L("Suscribirse en Medpedia ↗", "Subscribe on Medpedia ↗")}</a></p>'
                f'<p class="mini">{L("Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de ningún examen oficial (MIR, EIR u otros).", "No claim of official accreditation. The questions do not replace the syllabus of any official examination.")}</p></div></section>')

    # ----- urgencias -----
    urg_h = "".join(f'<a href="{href(f"{rw[0]}/{rw[3]}")}"><span>{i:02d}</span><strong>{E(rw[5] if es else rw[6])} →</strong></a>' for i, rw in enumerate(groups["urgencias|Urgencias hematológicas"][:6], 1))
    urg = (f'<section class="osec" id="urgencias"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Urgencias", "Emergencies")}</span><h2>{L("Cuándo ir ya.", "When to go now.")}</h2></div>'
           f'<p>{L("Qué hacer y qué no hacer mientras llega la ayuda. No clasifican la gravedad de tu caso: ante la duda, urgencias o 112.", "What to do and what not to do while help arrives. They do not grade the severity of your case: if in doubt, go to A&E or call emergency services.")}</p></div>'
           f'<div class="oroutes">{urg_h}</div><p class="omore"><a href="{sec_url("urgencias")}">{L(f"Las {n_urg} urgencias hematológicas →", f"All {n_urg} haematological emergencies →")}</a></p></div></section>')

    # ----- pruebas y tratamientos, por grupos -----
    def grouped(sec):
        out, seen = "", []
        for rw in cat:
            if rw[0] == sec and rw[7] not in seen:
                seen.append(rw[7])
        picks = []
        while len(picks) < 6 and any(groups[f"{sec}|{ge}"][len([p for p in picks if p[7] == ge]):] for ge in seen):
            for ge in seen:
                rows = groups[f"{sec}|{ge}"]
                i = len([p for p in picks if p[7] == ge])
                if i < len(rows) and len(picks) < 6:
                    picks.append(rows[i])
        return f'<div class="ocard otopics two">{"".join(topic(rw) for rw in picks)}</div>'
        return out
    pru = (f'<section class="osec" id="pruebas"><div class="wrap"><div class="ointro"><span class="oalabel">{L("Diagnóstico", "Diagnosis")}</span><h2>{L("De la muestra<br>al diagnóstico.", "From the sample<br>to diagnosis.")}</h2>'
           f'<p>{L(f"Hemograma, morfología, hemostasia, médula ósea y diagnóstico molecular. {n_pru} fichas para comprender qué estudia cada prueba, cómo se prepara, qué puede alterar el resultado y qué no permite concluir.", f"Blood count, morphology, haemostasis, bone marrow and molecular diagnosis. {n_pru} articles explaining what each test looks at, how to prepare, what can distort the result and what it cannot tell you.")}</p></div>'
           f'{grouped("pruebas")}<p class="omore"><a href="{sec_url("pruebas")}">{L(f"Las {n_pru} pruebas →", f"All {n_pru} tests →")}</a></p></div></section>')
    tra = (f'<section class="osec" id="tratamientos"><div class="wrap"><div class="ointro"><span class="oalabel">{L("Tratamiento", "Treatment")}</span><h2>{L("De la indicación<br>a la recuperación.", "From clinical indication<br>to recovery.")}</h2>'
           f'<p>{L(f"Hierro y vitaminas, transfusión, tratamientos de la hemostasia, quimioterapia, inmunoterapia, trasplante y terapias celulares. Cada una de las {n_tra} fichas de tratamientos y {n_far} de fármacos explica indicaciones, alternativas, riesgos y seguimiento, con bibliografía.", f"Iron and vitamins, transfusion, haemostatic treatments, chemotherapy, immunotherapy, transplantation and cell therapies. Each of the {n_tra} treatment and {n_far} medicine articles explains indications, alternatives, risks and follow-up, with references.")}</p></div>'
           f'{grouped("tratamientos")}'
           f'<p class="onotice">{L("Las fichas no dan pautas, dosis ni indicaciones individualizadas: remiten a la ficha técnica y a tu profesional. Nunca cambies ni suspendas un anticoagulante o un antiagregante sin consultarlo.", "The articles give no individual prescriptions, doses or treatment indications: they refer you to the product information and your clinician. Never change or stop an anticoagulant or antiplatelet drug without advice.")}</p>'
           f'<p class="omore"><a href="{sec_url("tratamientos")}">{L(f"Los {n_tra} tratamientos →", f"All {n_tra} treatments →")}</a> · <a href="{sec_url("farmacos")}">{L(f"Los {n_far} fármacos →", f"All {n_far} medicines →")}</a></p></div></section>')

    # ----- historia y personajes: cronología breve -----
    TL = [("1674", "Antonie van Leeuwenhoek describe los glóbulos rojos con sus microscopios caseros.", "Antonie van Leeuwenhoek describes red blood cells with his home-made microscopes.", ["personajes/antonie-van-leeuwenhoek", "historia/historia-de-la-hematologia-de-los-humores-al-microscopio"]),
          ("1845", "Virchow y Bennett describen por separado la leucemia: Virchow la llama «sangre blanca».", "Virchow and Bennett independently describe leukaemia: Virchow calls it “white blood”.", ["personajes/rudolf-virchow", "historia/historia-de-la-leucemia-de-virchow-al-imatinib"]),
          ("1901", "Karl Landsteiner descubre los grupos sanguíneos ABO y hace posible la transfusión segura.", "Karl Landsteiner discovers the ABO blood groups and makes safe transfusion possible.", ["personajes/karl-landsteiner", "historia/historia-de-la-transfusion-de-sangre"]),
          ("1905", "Paul Morawitz formula la teoría clásica de la coagulación: protrombina, trombina, fibrinógeno y fibrina.", "Paul Morawitz sets out the classical theory of coagulation: prothrombin, thrombin, fibrinogen and fibrin.", ["personajes/paul-morawitz", "historia/historia-de-la-coagulacion-de-la-teoria-clasica-a-la-cascada"]),
          ("1926", "Erik von Willebrand describe en las islas Åland la enfermedad hemorrágica que lleva su nombre.", "Erik von Willebrand describes, in the Åland Islands, the bleeding disorder that bears his name.", ["personajes/erik-von-willebrand", "historia/historia-de-la-hemofilia-la-enfermedad-real"]),
          ("1936", "Frederic Duran i Jordà organiza en Barcelona un servicio de transfusión con sangre conservada y transportada al frente.", "Frederic Duran i Jordà sets up in Barcelona a transfusion service with stored blood carried to the front.", ["personajes/frederic-duran-i-jorda", "historia/historia-de-la-donacion-de-sangre-en-espana"]),
          ("1940", "Karl Paul Link aísla el dicumarol del trébol dulce: nacen los anticoagulantes orales.", "Karl Paul Link isolates dicoumarol from sweet clover: oral anticoagulants are born.", ["personajes/karl-paul-link", "historia/historia-de-los-anticoagulantes-del-trebol-dulce-a-los-anticoagulantes-directos"]),
          ("1949", "Linus Pauling demuestra que la drepanocitosis se debe a una hemoglobina anómala: la primera «enfermedad molecular».", "Linus Pauling shows that sickle cell disease is caused by an abnormal haemoglobin: the first “molecular disease”.", ["personajes/linus-pauling", "historia/historia-de-la-drepanocitosis-la-primera-enfermedad-molecular"]),
          ("1964", "Se propone la cascada de la coagulación y Judith Pool descubre el crioprecipitado, el primer concentrado eficaz para la hemofilia.", "The coagulation cascade is proposed and Judith Pool discovers cryoprecipitate, the first effective concentrate for haemophilia.", ["personajes/judith-pool", "historia/historia-de-la-coagulacion-de-la-teoria-clasica-a-la-cascada"]),
          ("1957-1990", "E. Donnall Thomas realiza los primeros trasplantes de médula ósea y recibe el Nobel en 1990.", "E. Donnall Thomas performs the first bone marrow transplants and receives the Nobel Prize in 1990.", ["personajes/edward-donnall-thomas", "historia/historia-del-trasplante-de-medula-osea"]),
          ("1973-2001", "Janet Rowley identifica la translocación del cromosoma Filadelfia y Brian Druker lleva el imatinib a la leucemia mieloide crónica.", "Janet Rowley identifies the Philadelphia chromosome translocation and Brian Druker brings imatinib to chronic myeloid leukaemia.", ["personajes/janet-rowley", "personajes/brian-druker"]),
          ("2017-2023", "Llegan las células CAR-T, la terapia génica de la hemofilia y la edición genética CRISPR para la drepanocitosis.", "CAR-T cells, gene therapy for haemophilia and CRISPR gene editing for sickle cell disease arrive.", ["personajes/carl-june", "novedades/terapia-genica-en-hemofilia-donde-estamos", "novedades/edicion-genetica-crispr-en-drepanocitosis-y-talasemia"])]
    tl_h = "".join(f'<li><time>{y}</time><p>{E(L(a, b))}</p><p class="otl-l">' + alink(refs[0]) + '</p></li>' for y, a, b, refs in TL)
    historia = (f'<section class="osec ohist" id="historia"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("Historia y personajes", "History and people")}</span><h2>{L("Del microscopio de Leeuwenhoek<br>a la edición genética.", "From Leeuwenhoek’s microscope<br>to gene editing.")}</h2></div>'
                f'<p>{L("Tres siglos y medio de hematología en doce momentos. Cada uno enlaza con su historia y con las personas que lo hicieron posible.", "Three and a half centuries of haematology in twelve moments. Each one links to its history and to the people who made it possible.")}</p></div>'
                f'<ol class="otl">{tl_h}</ol><p class="omore"><a href="{sec_url("historia")}">{L(f"Las {n_his} fichas de historia →", f"All {n_his} history articles →")}</a> · <a href="{sec_url("personajes")}">{L(f"Los {n_per} personajes →", f"All {n_per} people →")}</a></p></div></section>')

    # ----- guías y fuentes · cómo está hecha cada ficha -----
    res_h = "".join(f'<a class="ores1" href="{u}" target="_blank" rel="noopener"><strong>{E(n)} ↗</strong><span>{E(L(a, b))}</span></a>' for n, a, b, u in SOURCES)
    steps = [(L("Comprender", "Understand"), L("Definición, biología, epidemiología y mecanismos.", "Definition, biology, epidemiology and mechanisms.")),
             (L("Evaluar", "Assess"), L("Síntomas, exploración, diagnóstico diferencial, pruebas y cuándo derivar.", "Symptoms, examination, differential diagnosis, tests and when to refer.")),
             (L("Tratar y acompañar", "Treat and support"), L("Opciones terapéuticas, seguimiento y educación, sin pautas individuales.", "Treatment options, follow-up and education, without individual regimens.")),
             (L("Documentar y revisar", "Document and review"), L("Autor, fuentes enlazadas, fecha real de actualización y estado de la revisión clínica independiente.", "Author, linked sources, genuine update date and status of independent clinical review."))]
    steps_h = "".join(f'<div class="ostep"><strong>{E(a)}</strong><p>{E(b)}</p></div>' for a, b in steps)
    guias = (f'<section class="osec" id="guias"><div class="wrap ogrid2"><div><span class="oalabel">{L("Biblioteca científica", "Scientific library")}</span><h2>{L("Guías y fuentes<br>para consultar.", "Guidelines and sources<br>to consult.")}</h2>'
             f'<p class="omuted">{L("Acceso directo a sociedades y organismos de referencia. Comprueba en cada documento su fecha, población y posibles actualizaciones. Los enlaces no implican aval ni colaboración.", "Direct access to specialist societies and reference organisations. Check each document’s date, target population and any updates. Links do not imply endorsement or collaboration.")}</p>'
             f'{res_h}<p class="omore"><a href="{sec_url("guias")}">{L("Guías y sociedades científicas →", "Guidelines and scientific societies →")}</a> · <a href="{g["PROJECT"][lang][2][0]}/">{L("Todas las fuentes →", "All sources →")}</a></p></div>'
             f'<div><span class="oalabel">{L("Cómo está hecha cada ficha", "How every article is built")}</span><h2>{L("Un modelo editorial<br>para cada tema.", "An editorial model<br>for every topic.")}</h2><div class="osteps">{steps_h}</div></div></div></section>')

    # ----- blog y preguntas frecuentes -----
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="ocard" href="blog/{p["slug"]}/"><span class="otag">{g["fdate"](p["date"], lang)}</span><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></a>' for p in posts)
    bl = (f'<section class="osec" id="blog"><div class="wrap"><div class="ohead"><div><span class="oalabel">Blog</span><h2>{L("Para leer con calma.", "Worth reading slowly.")}</h2></div>'
          f'<p>{L("Estudios recientes explicados, mitos sobre la sangre, anticoagulación en la vida diaria e historia de la hematología, con sus fuentes.", "Recent studies explained, blood myths, anticoagulation in daily life and the history of haematology, with their sources.")}</p></div><div class="ocards3">{bl}</div>'
          f'<p class="omore"><a href="blog/">{L("Todas las entradas →", "All posts →")}</a></p></div></section>') if bl else ""
    faq_rows = [rw for rw in cat if rw[0] == "preguntas-frecuentes"]
    faq = (f'<section class="osec" id="preguntas"><div class="wrap ofaq"><div><span class="oalabel">{L("Preguntas frecuentes", "Frequently asked questions")}</span><h2>{L("Respuestas cortas<br>a dudas de siempre.", "Short answers<br>to common questions.")}</h2>'
           f'<p class="omuted">{L("¿Ferritina baja sin anemia? ¿Ibuprofeno con anticoagulantes? ¿Un dímero D alto es una trombosis? Cada respuesta enlaza con las fichas completas.", "Low ferritin without anaemia? Ibuprofen with anticoagulants? Does a raised D-dimer mean a clot? Every answer links to the full articles.")}</p>'
           f'<p class="omore"><a href="{sec_url("preguntas-frecuentes")}">{L("Todas las preguntas →", "All questions →")}</a></p></div><div class="ocard otopics two">{"".join(topic(rw) for rw in faq_rows[:6])}</div></div></section>')

    # ----- preparar la consulta -----
    checks = [("Cuándo empezaron los síntomas y cómo han cambiado", "When the symptoms started and how they have changed"), ("Sangrados, moratones, trombosis o transfusiones previas, propios y en la familia", "Previous bleeding, bruising, clots or transfusions, yours and in the family"),
              ("Medicamentos, anticoagulantes, suplementos y alergias", "Medicines, anticoagulants, supplements and allergies"), ("Análisis e informes anteriores, con sus fechas y unidades", "Previous blood tests and reports, with their dates and units"),
              ("Preguntas y prioridades para la consulta", "Questions and priorities for the appointment")]
    chk_h = "".join(f'<label class="ocheck"><input type="checkbox"> {E(L(a, b))}</label>' for a, b in checks)
    consulta = (f'<section class="osec" id="pacientes"><div class="wrap ogrid2"><div><span class="oalabel">{L("Preparar la consulta", "Prepare for your appointment")}</span><h2>{L("Mejor información.<br>Mejor conversación.", "Better information.<br>Better conversations.")}</h2>'
                f'<p class="omuted">{L("Una lista práctica para ordenar lo que quieres comentar. No se guarda ni se envía ningún dato.", "A practical checklist to organise what you want to discuss. No information is stored or sent.")}</p>'
                f'<div id="ochecklist">{chk_h}</div><p class="osmall" id="ocheckn" role="status" aria-live="polite">{L("0 de 5 puntos preparados", "0 of 5 items prepared")}</p></div>'
                f'<div class="ocard"><span class="oalabel">{L("Aprender y conectar", "Learn and connect")}</span><h3>{L("Laboratorio, enfermería y atención primaria", "Laboratory, nursing and primary care")}</h3>'
                f'<p>{L("La atención hematológica coordina laboratorio, banco de sangre, enfermería, atención primaria, pediatría, medicina interna, genética y otras especialidades. La información para pacientes y cuidadores acompaña todo el proceso.", "Haematology care coordinates the laboratory, blood bank, nursing, primary care, paediatrics, internal medicine, genetics and other specialties. Information for patients and carers supports the whole journey.")} {alink("la-sangre/hematologia-laboratorio-enfermeria-y-atencion-primaria-quien-hace-que", L("Quién hace qué →", "Who does what →"))}</p>'
                f'<a class="ores1" href="https://fedhemo.com/" target="_blank" rel="noopener"><strong>{L("Federación Española de Hemofilia", "Spanish Haemophilia Federation")} ↗</strong><span>{L("Asociaciones y recursos para personas con hemofilia y otras coagulopatías.", "Associations and resources for people with haemophilia and other bleeding disorders (in Spanish).")}</span></a>'
                f'<a class="ores1" href="https://www.fcarreras.org/" target="_blank" rel="noopener"><strong>{L("Fundación Josep Carreras", "Josep Carreras Foundation")} ↗</strong><span>{L("Leucemia, donación de médula ósea (REDMO) e información para pacientes.", "Leukaemia, bone marrow donation (REDMO) and patient information.")}</span></a>'
                f'<a class="ores1" href="https://medpedia.net/" target="_blank" rel="noopener"><strong>Medpedia ↗</strong><span>{L("El portal general de la red y los exámenes de todas las especialidades.", "The network’s main portal and exams for every specialty.")}</span></a></div></div></section>')
    consulta_js = ("<script>(function(){var B=document.getElementById('ochecklist'),n=document.getElementById('ocheckn');if(!B||!n)return;var ES=" + json.dumps(es) + ";"
                   "function c(){var k=B.querySelectorAll('input:checked').length;n.textContent=ES?(k+' de 5 puntos preparados'):(k+' of 5 items prepared');}B.addEventListener('change',c);c();})();</script>")

    # ----- red de pedias y responsabilidad editorial -----
    net_h = "".join(f'<a href="{u}" target="_blank" rel="noopener">{a}</a>' for a, u in NET)
    red = (f'<section class="osec" id="red"><div class="wrap"><div class="ohead"><div><span class="oalabel">{L("La red de pedias médicas", "The medical encyclopedia network")}</span><h2>{L("Una sangre, un cuerpo, una red.", "One blood, one body, one network.")}</h2></div>'
           f'<p>{L("La sangre llega a todos los órganos: la hematología se cruza con la oncología, la cardiología, la obstetricia, la pediatría y los fármacos. La red conecta cada especialidad; Medpedia reúne la formación.", "Blood reaches every organ: haematology meets oncology, cardiology, obstetrics, paediatrics and medicines. The network connects each specialty; Medpedia brings the training together.")}</p></div>'
           f'<div class="onet">{net_h}</div></div></section>')
    P0, P1, P2 = (g["PROJECT"][lang][k][0] for k in range(3))
    editorial = (f'<section class="osec" id="proyecto"><div class="wrap"><aside class="oedit"><div><h2>{L("Una enciclopedia con responsabilidad editorial.", "An encyclopedia with editorial responsibility.")}</h2>'
                 f'<p>{L("Autor identificado, fuentes enlazadas en cada ficha, fecha real de actualización y el estado de la revisión clínica independiente indicado ficha a ficha. Distingue un hallazgo analítico de un diagnóstico y lo que hace cada profesional. Independiente de laboratorios farmacéuticos y centros: sin publicidad ni productos patrocinados.", "Named author, linked sources in every article, genuine update date and the status of independent clinical review shown article by article. It separates a laboratory finding from a diagnosis and explains what each professional does. Independent of pharmaceutical companies and clinics: no advertising or sponsored products.")}</p>'
                 f'<p><a href="{P0}/">{L("Quién está detrás →", "About →")}</a> · <a href="{P2}/">{L("Fuentes →", "Sources →")}</a> · <a href="https://medpedia.net/" target="_blank" rel="noopener">Medpedia ↗</a></p></div>'
                 f'<a class="obtn" href="{P1}/">{L("Ver el enfoque editorial", "Read the editorial approach")}</a></aside></div></section>')

    body = ('<div class="och">' + hero + portals + alert + laminas + sangre + hemo_spot + hemostasia + oncologia + trans + aprender + urg + pru + tra + historia
            + bl + guias + faq + consulta + consulta_js + editorial + zoom_dlg + '</div>')
    title = L("Hematopedia | Hematología, coagulación y enfermedades de la sangre", "Hematopedia | Haematology, coagulation and blood disorders")
    desc = L("Enciclopedia de hematología en español y en inglés: enfermedades de la sangre, hemostasia, trombosis y anticoagulación, leucemias, linfomas y mieloma, transfusión y trasplante, urgencias, pruebas, tratamientos y fármacos, con fuentes científicas actuales.",
             "An encyclopedia of haematology in English and Spanish: blood disorders, haemostasis, thrombosis and anticoagulation, leukaemia, lymphoma and myeloma, transfusion and transplantation, emergencies, tests, treatments and medicines, with up-to-date scientific sources.")
    g["write"](path, g["page"](lang, path, title, desc, body, full_title=True))


# ---------- Blog: src/blog/<lang>/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = g["blog_dir"](lang)
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d), reverse=True):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", fn)
        if not m:
            continue
        meta, body = g["read_md"](os.path.join(d, fn))
        meta.update(date=m.group(1), slug=m.group(2), body=body)
        if meta.get("date") <= max(g["TODAY"], __import__("datetime").date.today().isoformat()) or os.environ.get("BLOG_FUTURO") == "1":
            out.append(meta)
    return out


def blog(lang, g, search):
    posts = blog_posts(lang, g)
    if not posts:
        return
    es = lang == "es"
    lp = "" if es else "en/"
    t = g["T"][lang]
    cards = []
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = g["prefix"](path)
        src_ = p["body"] if es else g["en_links"](p["body"], "blog")
        body = g["md"](src_, lang)
        fig = ""
        if p.get("img") and g["has_img"](p["img"]):
            fig = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero")
        disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if p.get("health") == "si" else ""
        fd = g["fdate"](p["date"], lang)
        head = (f'<header class="phead wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="{r}{lp}">{"Inicio" if es else "Home"}</a> › <a href="../">Blog</a></nav>'
                f'<span class="eyebrow">Blog · <time datetime="{p["date"]}">{fd}</time></span><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["desc"])}</p>'
                f'<p class="byline"><a href="{r}{lp}{g["PROJECT"][lang][0][0]}/">{esc(t["by"])}</a></p></header>')
        html_ = head + f'<div class="wrap article"><article class="prose">{disc}{fig}{body}</article></div>'
        html_ = html_.replace("@@R@@", r)
        g["write"](path + "index.html", g["page"](lang, path, p["title"], p["desc"], html_, ldtype="BlogPosting", og_type="article",
                   extra_ld={"datePublished": p["date"], "headline": p["title"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}},
                   og_img=p.get("img") if p.get("img") and g["has_img"](p["img"]) else None))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](html_)[:1200]})
        img = f'<span class="cimg"><img src="../{"../" if not es else ""}assets/img/{p["img"]}.jpg" alt="" width="640" height="360" loading="lazy" decoding="async"></span>' if p.get("img") and g["has_img"](p["img"]) else ""
        cards.append(f'<a class="card post" href="./{p["slug"]}/">{img}<span class="tag"><time datetime="{p["date"]}">{fd}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{"Leer →" if es else "Read →"}</span></a>')
    path = f"{lp}blog/"
    title = "Blog de Hematopedia" if es else "Hematopedia blog"
    desc = ("Entradas sobre la sangre: estudios recientes explicados, anemia y hierro, coagulación y anticoagulantes, urgencias que no pueden esperar, mitos frecuentes e historia de la hematología. Las entradas anteriores se conservan siempre."
            if es else "Posts on blood: recent studies explained, anaemia and iron, clotting and anticoagulants, emergencies that cannot wait, common myths and the history of haematology. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


