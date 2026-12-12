# Guía de redacción de Hematopedia

Hematopedia (hematopedia.com) es una enciclopedia de **hematología y hemoterapia** en castellano y en inglés, con el mismo protagonismo para las dos. Sigue la portada que diseñó Alex: **tres grandes áreas** (**enfermedades de la sangre** no oncológicas, **hemostasia: coagulación y trombosis** —área propia y prioritaria, la más desarrollada de la web— y **hematología oncológica**) más el área transversal (**transfusión, trasplante y terapia celular**, infancia, embarazo y cuidados), con secciones de cómo funciona la sangre, síntomas y resultados del análisis, urgencias, pruebas, tratamientos, fármacos, guías, novedades, historia, personajes y preguntas frecuentes. Es gemela de Orlpedia, Oculopedia, Oncolopedia, Cardiolopedia y Neurolopedia, dentro de la red de Medpedia (medpedia.net). Autor: **Alejandro Rosàs, médico de familia** con más de 38 años en atención primaria (escribe con la voz de un clínico de primaria que pide e interpreta hemogramas a diario, controla anticoagulados y sabe cuándo derivar; nunca se presenta como hematólogo). Público: **pacientes y familias**, estudiantes de medicina, enfermería y técnicos de laboratorio, residentes (MIR de hematología y de medicina familiar) y profesionales de atención primaria. Lenguaje claro pero riguroso, sin alarmar. Castellano de España. Hoy es **12 de diciembre de 2026**.

Lema: «Comprender la sangre. Conectar el conocimiento.» (en inglés: «Understand blood. Connect the knowledge.»). Principios que la web repite: **un resultado analítico necesita contexto clínico** (la web no interpreta análisis individuales ni diagnostica; los intervalos de referencia dependen del laboratorio, la edad, el sexo y el embarazo); distingue **hallazgo analítico** de **diagnóstico**; distingue lo que hace el **hematólogo** (diagnóstico y tratamiento de enfermedades de la sangre, la médula, los ganglios y la coagulación; hemoterapia, trasplante y terapia celular), el **laboratorio de hematología y el banco de sangre**, la **enfermera** (educación, catéteres, autoinyección, control del INR, cuidados del trasplante), el **médico y el pediatra de familia** (hemograma, ferropenia, control del anticoagulado, sospecha de trombosis o de cáncer de la sangre, derivación) y otros especialistas (oncología, medicina interna, nefrología, obstetricia, reumatología, genética); explica **indicaciones, alternativas, riesgos y seguimiento**, pero **sin pautas ni dosis individualizadas** (remite a la ficha técnica y al profesional); cada cifra lleva su **año y su fuente**. La web es independiente: no recomienda centros ni marcas comerciales.

Alex pide **máxima calidad científica, como en Oculopedia y Orlpedia**: contenidos **muy completos y extensos**, con **fuentes vigentes, pertinentes, fiables y contrastadas**, y **sobre todo la hemostasia** (coagulación, plaquetas, hemorragia, trombosis y anticoagulación) desarrollada con especial profundidad.

**Textos propios.** Redacta de cero; no copies ni parafrasees textos de ninguna web.

El catálogo completo (sección, número, slugs, títulos, grupos e imagen) está en `/home/user/hematopedia/CATALOGO.txt`. **Solo enlaza a fichas del catálogo.**

Modelos del formato (de la gemela Pulmonopedia; léelos antes de empezar: tono, densidad de datos y estructura son el modelo, el contenido debe ser nuevo):
- Enfermedad: `/home/user/hematopedia/tools/EJEMPLO-pulmo-enfermedad.md` (y su versión inglesa `EJEMPLO-pulmo-enfermedad-EN.md`)
- Prueba: `tools/EJEMPLO-pulmo-prueba.md` · Fármaco: `tools/EJEMPLO-pulmo-farmaco.md` · Guía: `tools/EJEMPLO-pulmo-guia.md` · Novedad: `tools/EJEMPLO-pulmo-novedad.md` · Personaje: `tools/EJEMPLO-pulmo-personaje.md`

## Enfoque de atención primaria y de equipo (lo pide Alex)

En cada ficha de problema de salud incluye, cuando aplique:
- **Qué se hace en atención primaria** (anamnesis dirigida, historia de sangrado con escalas como ISTH-BAT, exploración de piel, mucosas, ganglios, hígado y bazo, hemograma con frotis, ferritina, reticulocitos, B12 y folato, coagulación básica, dímero D con escalas de probabilidad, revisión de fármacos) y **cuándo derivar** al hematólogo: **urgente (el mismo día, urgencias hospitalarias)**, preferente, por **vía rápida de sospecha de cáncer** o normal (tabla breve de criterios de derivación). Recuerda: **blastos en sangre periférica**, **pancitopenia no explicada**, **plaquetas < 20 × 10⁹/L o con sangrado**, **hemólisis con esquistocitos** (sospecha de PTT/SHU), **neutrófilos < 0,5 × 10⁹/L con fiebre**, **hiperleucocitosis** o **hipercalcemia con insuficiencia renal y paraproteína** son urgentes; **adenopatías > 1,5-2 cm que persisten más de 4-6 semanas sin causa**, **esplenomegalia no explicada** o **paraproteína con datos CRAB** se estudian por vía rápida.
- **El papel de enfermería** (educación del paciente anticoagulado, autocontrol del INR, administración de heparina, cuidados de catéteres y reservorios, aislamiento y prevención de infecciones en neutropenia, profilaxis domiciliaria de la hemofilia, cuidados del trasplante y de la terapia CAR-T), del **laboratorio y el banco de sangre**, de **fisioterapia** (artropatía hemofílica) y del **trabajo social y la psicooncología** cuando proceda.
- **Qué no hacer** (p. ej. no dar hierro «por si acaso» sin confirmar ferropenia ni buscar su causa; no tratar una anemia macrocítica con ácido fólico sin descartar déficit de B12; no pedir estudios de trombofilia de forma indiscriminada ni durante la fase aguda o con anticoagulación; no interpretar un dímero D sin probabilidad clínica; no suspender un anticoagulante por cuenta propia; no combinar anticoagulantes con AINE sin indicación; no poner inyecciones intramusculares a personas con hemofilia o con plaquetas muy bajas; no transfundir plaquetas en la PTT o la TIH salvo hemorragia grave; no usar heparina si se sospecha TIH).

## Secciones

| ES | EN | Qué contiene |
|---|---|---|
| la-sangre | the-blood | Cómo funciona: composición de la sangre, médula y hematopoyesis, glóbulos rojos, blancos y plaquetas, plasma, hemostasia, cascada de la coagulación y fibrinólisis, hierro, B12 y folato, bazo y linfático, grupos sanguíneos; y salud y prevención |
| sintomas | symptoms | Del síntoma o del resultado del análisis al contexto: cansancio y palidez, moratones, petequias, sangrados, pierna hinchada, ganglios, fiebre, hemoglobina baja o alta, leucocitos, plaquetas, ferritina, VCM, coagulación alargada (orienta, no diagnostica) |
| enfermedades | conditions | Hematología no oncológica: anemias y hierro, hemólisis y hemoglobinopatías, citopenias y fallo medular, leucocitos, bazo e histiocitos |
| hemostasia | haemostasis | **Área prioritaria**: plaquetas y microangiopatías, trastornos hemorrágicos, trombosis y trombofilia, hemostasia en situaciones especiales y anticoagulación en la práctica |
| oncologia | blood-cancers | Leucemias, linfomas, gammapatías y mieloma, neoplasias mieloides y mastocitos, clasificación y vida con un cáncer de la sangre |
| transfusion-y-trasplante | transfusion-and-transplant | Hemoterapia y transfusión, trasplante y terapia celular, infancia, embarazo y cuidados |
| urgencias | emergencies | Urgencias hematológicas |
| pruebas | tests | Sangre periférica, hemostasia, médula, diagnóstico avanzado y transfusión |
| tratamientos | treatments | Soporte y no oncológicos, tratamientos de la hemostasia, oncohematológicos y celulares |
| farmacos | drugs | Anticoagulantes, antitrombóticos y antídotos, serie roja, plaquetas e inmunidad, fármacos oncohematológicos |
| guias | guidelines | Sociedades científicas, guías y documentos de consenso |
| novedades | advances | Avances recientes con sus estudios |
| historia | history | Historia de la hematología, la transfusión y la coagulación |
| personajes | people | Personas que marcaron la especialidad |
| preguntas-frecuentes | faq | Dudas habituales |

## Dónde se guarda cada ficha

- Castellano: `/home/user/hematopedia/src/es/<sección ES>/<nº>-<slug ES>.md`
- Inglés: `/home/user/hematopedia/src/en/<sección EN>/<nº>-<slug EN>.md` (mismo número que la española).

Ejemplo: `src/es/hemostasia/15-hemofilia-a.md` y `src/en/haemostasis/15-haemophilia-a.md` (con el número y slug que dé el catálogo).

Crea las carpetas si no existen. No toques ningún otro archivo. No ejecutes el generador (`build.py`) ni uses `/mnt/project-files`.

## Cabecera (front matter)

Exactamente así, una clave por línea, sin comillas, sin líneas en blanco dentro:

```
---
title: Hemofilia A
desc: Una o dos frases (máx. ~260 caracteres) que resumen la ficha; salen en las tarjetas, en Google y en el buscador.
img: hemost-hemofilia-a
img_alt: Texto alternativo breve de la imagen
img_pie: Pie de foto de una frase, genérico.
health: si
grupo: Trastornos hemorrágicos
rel: pruebas/estudio-de-factores-de-la-coagulacion-e-inhibidores, tratamientos/profilaxis-en-la-hemofilia, hemostasia/inhibidores-en-la-hemofilia, farmacos/emicizumab-y-nuevos-farmacos-de-la-hemofilia
---
```

- `title`: el del catálogo (puedes acortarlo ligeramente). `img`: la clave del catálogo, tal cual. `img_alt` e `img_pie`: genéricos y prudentes.
- `health: si` en todas las fichas salvo personajes e historia.
- `grupo`: el del catálogo, en el idioma de la ficha.
- `rel`: 3 a 6 fichas relacionadas, siempre con la **ruta española** `sección-es/slug-es`, también en las fichas inglesas.
- No pongas `revisor`, `especialidad` ni `revision`.
- Personajes: en vez de `img_alt`/`img_pie`/`health`, usan `vida` (p. ej. `1868–1943`), `pais`, `campo`, `aporte` (una frase corta), `premio` (o `—`) e `img`. Mira el ejemplo de personaje.

## Recuadro «En resumen» (obligatorio en la sangre, síntomas, enfermedades, hemostasia, oncología, transfusión y trasplante, urgencias y novedades; recomendable en el resto)

Justo después de la cabecera, antes del primer `##`:

```
**En resumen**

- **Qué es:** …
- **Cuánto afecta:** … (cifra clave con año y fuente)
- **Síntomas o cómo se detecta:** …
- **Tratamiento y seguimiento:** …
- **Cuándo consultar o ir a urgencias:** …
```

En inglés: `**In brief**` con `What it is`, `How common it is`, `Symptoms or how it is found`, `Treatment and follow-up`, `When to get help`. En síntomas y resultados: Qué puede significar · Causas más frecuentes · Signos de alarma · Quién lo valora. En urgencias: Qué es · Qué hacer ya · Qué no hacer · Cuándo ir a urgencias o llamar al 112. En la sangre y en transfusión: Qué es · Por qué importa · Qué recomiendan las guías · Cuándo consultar. En pruebas: Para qué sirve · Cómo se hace · Qué significa el resultado · Limitaciones. En tratamientos y fármacos: Qué es · Para qué se usa · Beneficios y riesgos · Alternativas. En novedades: Qué es · Qué ha demostrado · Estado actual · Qué falta por saber. En historia: Qué pasó · Cuándo y dónde · Quiénes · Qué cambió.

## Enlaces internos

- En el cuerpo, rutas relativas a la **versión española**, también en las fichas inglesas (el generador las convierte):
  - misma sección: `[hemofilia B](../hemofilia-b/)`
  - otra sección: `[TP, INR y TTPa](../../pruebas/tiempo-de-protrombina-inr-y-ttpa/)`
- Entre 8 y 18 enlaces internos por ficha, donde ayuden. Nunca a fichas que no estén en el catálogo (comprueba el slug exacto en CATALOGO.txt).
- Conecta siempre: **síntoma/resultado ↔ enfermedad ↔ prueba ↔ tratamiento ↔ fármaco ↔ guía ↔ historia/personaje ↔ pregunta frecuente**, y **hematología ↔ laboratorio ↔ enfermería ↔ atención primaria** cuando proceda.
- **No** enlaces a Medicapedia, Farmacos.ai ni otras pedias: el generador añade esos recuadros solo.
- Enlaces externos solo a fuentes fiables: SEHH, SETH, GEHEP/grupos cooperativos españoles (PETHEMA, GELTAMO, GEM, GELLC, GETH-TC), FEHH (Federación Española de Hemofilia), Fundación Josep Carreras y REDMO, ONT, Ministerio de Sanidad (Plan Nacional de Hemoterapia, criterios de donación), AEMPS (CIMA), EMA, FDA, ASH, ISTH, EHA, BSH, WFH, ELN, IMWG, EBMT, NCCN, ESMO, ESC, CHEST, NICE, AABB, OMS/WHO, CDC, NHLBI, NCI, Orphanet, Cochrane, PubMed, DOI, revistas (Blood, The Lancet Haematology, Journal of Thrombosis and Haemostasis, Haematologica, British Journal of Haematology, Leukemia, Blood Advances, Transfusion, NEJM, Lancet, JAMA, BMJ).

## Estructura y extensión

`##` para secciones y `###` para subsecciones. Tablas en Markdown cuando ayuden (cifras, intervalos de referencia orientativos con unidades, diagnóstico diferencial, clasificaciones, criterios de derivación, comparaciones de tratamientos, cronologías). Negritas para las ideas clave. La última sección es siempre `## Fuentes` (en inglés `## Sources`), lista numerada.

Cajas destacadas: un párrafo que empiece por `**Señales de alarma**`, `**Acude a urgencias**`, `**Importante**` (en inglés `**Warning signs**`, `**Act immediately**`, `**Important**`) se muestra como recuadro. En problemas de salud y urgencias incluye siempre cuándo consultar y cuándo ir a urgencias. **De inmediato** (urgencias o 112): sangrado abundante que no se detiene, vómitos con sangre o heces negras, sangrado tras un golpe en la cabeza en una persona anticoagulada o con hemofilia, dolor de cabeza intenso brusco en anticoagulados, falta de aire brusca o dolor torácico (posible embolia pulmonar), fiebre ≥ 38 °C durante una quimioterapia o con neutropenia conocida, petequias extensas con sangrado de mucosas, confusión o fiebre con moratones extensos, dolor de espalda con debilidad de piernas en el mieloma, priapismo, dolor torácico o síntomas neurológicos en la drepanocitosis. **En horas o en uno o dos días**: pierna hinchada, caliente y dolorosa; petequias sin sangrado; palidez intensa con cansancio progresivo; ganglios que crecen rápido. En inglés, si se da un teléfono: «112 in Europe, 999 in the UK, or your local emergency number».

Extensión de la ficha española (la inglesa, equivalente y completa, no un resumen). Alex pide fichas **muy completas**:

- **Enfermedades, hemostasia, oncología y urgencias: 1.700-2.500 palabras.** En resumen · Qué es (con la fisiopatología necesaria) · Cuánto afecta (mundo, Europa y España, con año y fuente) · Causas y factores de riesgo · Síntomas · Diagnóstico (análisis y pruebas, enlazadas; criterios y clasificación vigentes —OMS 2022/ICC 2022 en neoplasias— si los hay) y diagnóstico diferencial (tabla) · Tratamiento (opciones con su eficacia según los estudios y sus riesgos, sin dosis) · Qué se hace en atención primaria y cuándo derivar (tabla) · Prevención · Seguimiento y pronóstico · Señales de alarma · Mitos y realidades · Preguntas para la consulta · Fuentes. En urgencias, pon arriba «Qué hacer ya» con pasos claros.
- **Síntomas y resultados del análisis: 1.300-2.000 palabras.** En resumen · Qué es y cómo describirlo (o qué mide el parámetro, con intervalos de referencia orientativos y unidades) · Causas por frecuencia y gravedad (tabla) · Signos de alarma · Qué preguntará y explorará el profesional · Quién lo valora · Qué puedes hacer mientras · Fuentes.
- **La sangre y transfusión y trasplante: 1.300-2.100 palabras**, con tablas cuando proceda (valores orientativos por edad y sexo, factores de la coagulación, compatibilidad ABO/Rh, componentes sanguíneos, fases del trasplante, quién hace qué).
- **Pruebas: 1.100-1.800 palabras.** Para qué sirve · Cribado o diagnóstico · Cómo se prepara y cómo se hace (tubo, citrato y llenado, ayuno, interferencias: anticoagulantes, embarazo, fase aguda) · Qué se siente · Resultados y su interpretación general (tabla) · Sensibilidad, especificidad y limitaciones · Riesgos · Fuentes.
- **Tratamientos y fármacos: 1.200-2.000 palabras.** Qué es · Indicaciones · Cómo actúa o cómo se hace · Eficacia (con estudios y cifras) · Efectos adversos, interacciones y contraindicaciones · Antes y después · Errores frecuentes · Alternativas · Situación en España (financiación, AEMPS, informes de posicionamiento terapéutico) cuando la sepas con seguridad · Fuentes.
- **Guías: 900-1.500 palabras.** Quién la publica, edición vigente y año, recomendaciones clave (tabla), cómo usarla, diferencias entre sociedades, enlaces oficiales.
- **Novedades: 1.000-1.600 palabras.** Estudios clave (nombre, año, revista, población, resultado con cifras) · Estado actual (aprobación FDA/EMA, disponibilidad en España) **solo con lo que sepas con seguridad**, con mes y año · Límites · Qué falta por saber.
- **Historia: 1.200-1.900 palabras.** En resumen · Contexto · Cronología (tabla) · Protagonistas · Qué cambió para los pacientes · Sombras (cuando las haya) · Legado hoy · Fuentes (historia de la medicina contrastada).
- **Personajes: 700-1.100 palabras.** Quién fue · Su gran aportación · Otras aportaciones · Anécdotas verificadas y mitos desmontados · Controversias si las hubo · Su legado hoy · Fuentes.
- **Preguntas frecuentes: 600-1.000 palabras**, empezando por la respuesta corta.

## Rigor: fuentes vigentes y pertinentes

**Cada ficha cita fuentes vigentes y pertinentes**: la edición en vigor de las guías y documentos de consenso, y los estudios que sostienen lo que se afirma, sea cual sea su año. Si existe una actualización, cita la actualización. Usa la búsqueda web con mucha moderación (como máximo 1-2 búsquedas por ficha y solo para lo que dudes: el cupo es compartido entre muchos redactores). Si no puedes comprobar algo, no lo inventes: cítalo de forma menos detallada o quítalo.

Referencias de partida (comprueba la edición vigente si dudas):
- **España:** SEHH (guías y documentos de consenso; grupos PETHEMA, GELTAMO, GEM, GELLC, GETH-TC, GEMFIN), SETH (guías de tromboprofilaxis, anticoagulación, trombofilia; registro RIETE), Ministerio de Sanidad (criterios de donación, Plan Nacional de Hemoterapia, informes de posicionamiento terapéutico de anticoagulantes orales), AEMPS (CIMA), ONT y REDMO (Fundación Josep Carreras), Federación Española de Hemofilia (FEDHEMO), semFYC (anemia ferropénica, anticoagulación en atención primaria), Guía de la SEHH-SETH sobre transfusión («Guía sobre la transfusión de componentes sanguíneos y derivados plasmáticos», SETS), REDECAN y SEOM (cifras de cáncer en España), registro RETI-SEHOP (cáncer infantil).
- **Internacional:** ASH (guías de TEV 2018-2020 y actualizaciones, PTI 2019, VWD ASH-ISTH-NHF-WFH 2021, drepanocitosis 2019-2020, TIH 2018), ISTH (guías y documentos de SSC; criterios de CID; ISTH-BAT; definiciones de hemorragia mayor), WFH (Guidelines for the Management of Hemophilia, 3.ª ed. 2020, y actualizaciones), ESC (embolia pulmonar 2019; fibrilación auricular 2024), CHEST (TEV 2021), NICE (NG158 venous thromboembolic diseases 2020/2023; NG89 VTE prevention; NG47 haematological cancers; NG12 suspected cancer), BSH (guías de anemia, ferropenia, transfusión, trombofilia, PTT, CID), OMS (clasificación 5.ª ed. 2022 de tumores hematolinfoides; anemia en el mundo), ICC 2022, ELN 2022 (LMA) y ELN 2020/2025 (LMC), iwCLL 2018, IMWG (criterios de mieloma 2014 y actualizaciones), Lugano 2014, IPSS-R e IPSS-M (SMD), EBMT Handbook 2024, ASTCT (gradación de SLC e ICANS 2019), AABB (transfusión de hematíes 2023), GBD (Lancet Haematology 2023, anemia), Globocan 2022.
- **Estudios clave:** EINSTEIN, AMPLIFY, RE-COVER, Hokusai-VTE, CARAVAGGIO y SELECT-D (cáncer), ARCADIA, PREVENT, HERDOO2; CRASH-2, WOMAN y HALT-IT (ácido tranexámico); ANNEXA-4; HAVEN (emicizumab), ensayos de terapia génica de hemofilia (HOPE-B, GENEr8-1), ATLAS (fitusirán), explorer7/8 (concizumab), BASIS (marstacimab); HERCULES y post-HERCULES (caplacizumab); CLIMB-111/121 (exa-cel); TRANSFORM, ZUMA-7, KarMMa-3, CARTITUDE-4; IRIS (imatinib); MAJIC; VIALE-A; RATIFY; ALLG; MAIA; CASSIOPEIA; ECHELON-1; POLARIX; ARTEMIS y LIBREXIA (factor XI) si los confirmas; MEDALIST y COMMANDS (luspatercept); ACTIVATE (mitapivat).
- **Libros:** Williams Hematology (10.ª ed.), Hoffbrand's Postgraduate Haematology (8.ª ed.), Wintrobe's Clinical Hematology (15.ª ed.), Hemostasis and Thrombosis (Colman), Sans-Sabrafen *Hematología clínica* (6.ª ed.), Manual de Hematología (SEHH).
- Cifras con su fuente y año en el propio texto. No inventes cifras, estudios, DOI ni URL. Si no estás seguro del DOI, cita sin DOI.
- Distingue lo establecido, lo que está en investigación y la desinformación («las espinacas curan la anemia», «la sangre se limpia con depuraciones», «el alcohol o el ajo sustituyen al anticoagulante», «quien tiene la sangre "espesa" debe tomar aspirina», «los suplementos de hierro sin control son inocuos», «la leucemia se contagia», terapias «alternativas» contra el cáncer de la sangre, bancos privados de cordón como seguro biológico).
- Nunca des consejo médico individual ni dosis personalizadas. Emergencias: **112** en España (en inglés: «112 in Europe, 999 in the UK, or your local emergency number»). Intoxicaciones (raticidas anticoagulantes): **Servicio de Información Toxicológica, 91 562 04 20**.
- Lenguaje respetuoso («persona con hemofilia», «persona con drepanocitosis», «persona que vive con un cáncer de la sangre»; evita «sufrir», «víctima», «hemofílico» como sustantivo); sin promesas imposibles.
- Inglés británico (haematology, haemoglobin, anaemia, leukaemia, haemophilia, oedema, tumour, paediatric, GP, A&E, NHS), mismo contenido y profundidad que la española, adaptando lo que sea solo de España (menciona la cifra española y añade, si la sabes, la del Reino Unido, con NHS/NICE/BSH).

## Imágenes

No hace falta buscar imágenes. Deja `img_alt` e `img_pie` genéricos.

## Al terminar

Ejecuta `python3 /home/user/hematopedia/tools/check.py <tus archivos .md>`: comprueba la pareja ES/EN, la cabecera, que los enlaces `../` apuntan a slugs del catálogo, el recuadro «En resumen» y que la ficha termina con `## Fuentes` / `## Sources`, y cuenta las palabras. Corrige lo que señale.
