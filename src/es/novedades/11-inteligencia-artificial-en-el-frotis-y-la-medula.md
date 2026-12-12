---
title: Inteligencia artificial en el frotis y la médula
desc: Las redes neuronales ya preclasifican leucocitos en el frotis, reconocen blastos y células de médula ósea e incluso intuyen mutaciones por la forma de las células. Qué está en uso, qué es investigación, sus límites y cómo se regula en Europa.
img: noveda-inteligencia-artificial-en-
img_alt: Ilustración de un microscopio conectado a una pantalla con células sanguíneas
img_pie: La inteligencia artificial ayuda a clasificar las células, pero el diagnóstico sigue siendo de profesionales.
health: si
grupo: Avances
rel: pruebas/frotis-de-sangre-periferica, pruebas/aspirado-y-biopsia-de-medula-osea, pruebas/hemograma-y-formula-leucocitaria, oncologia/leucemia-mieloide-aguda, oncologia/neoplasias-mielodisplasicas, la-sangre/hematologia-laboratorio-enfermeria-y-atencion-primaria-quien-hace-que
---
**En resumen**

- **Qué es:** El uso de algoritmos de **aprendizaje automático**, sobre todo **redes neuronales convolucionales**, para analizar imágenes digitalizadas de frotis de sangre periférica, aspirados y biopsias de médula ósea, y datos de citometría o del hemograma.
- **Qué ha demostrado:** Los **analizadores de morfología digital** preclasifican leucocitos en el frotis desde hace años (revisados por el ICSH en 2019). En investigación, modelos entrenados con decenas o cientos de miles de células reconocen blastos y células de médula con una precisión **comparable a la de citólogos expertos** (Matek, 2019 y 2021) y llegan a sugerir la **leucemia promielocítica aguda** o mutaciones como ***NPM1*** a partir de la imagen.
- **Estado actual:** Los preclasificadores de sangre periférica están implantados en muchos laboratorios, siempre con **validación por un profesional**. Los sistemas para médula ósea están en fase de validación o de implantación inicial. En la UE, son productos sanitarios de diagnóstico in vitro (Reglamento IVDR) y sistemas de **alto riesgo** según el Reglamento de Inteligencia Artificial (2024).
- **Qué falta por saber:** Si mejoran resultados clínicos (rapidez del diagnóstico, menos errores) en estudios prospectivos, cómo se comportan con poblaciones y tinciones distintas a las del entrenamiento y quién responde de los errores.

## Por qué el frotis y la médula

El [frotis de sangre periférica](../../pruebas/frotis-de-sangre-periferica/) y el [aspirado de médula ósea](../../pruebas/aspirado-y-biopsia-de-medula-osea/) son la base del diagnóstico morfológico desde los tiempos de Paul Ehrlich. Pero tienen dos problemas conocidos:

1. **Variabilidad entre observadores**: dos citólogos pueden discrepar al contar blastos, al valorar displasia (en las [neoplasias mielodisplásicas](../../oncologia/neoplasias-mielodisplasicas/), el umbral de displasia es del 10 % de las células de una línea) o al distinguir linfocitos reactivos de atípicos.
2. **Tiempo y escasez de expertos**: la fórmula manual de un frotis cuenta 100-200 células; un mielograma, 300-500. Requiere años de formación, y hay pocos citólogos expertos, sobre todo fuera de los hospitales grandes y en turnos de noche.

Las imágenes de células teñidas son, además, un material ideal para la visión por ordenador: estandarizables, abundantes y con un «patrón oro» (el diagnóstico integrado con [inmunofenotipo](../../pruebas/citometria-de-flujo-e-inmunofenotipo/), [citogenética](../../pruebas/citogenetica-y-fish/) y [biología molecular](../../pruebas/diagnostico-molecular-y-secuenciacion-masiva/)).

## Qué ya se usa en el laboratorio

### Analizadores de morfología digital

Cuando el [hemograma](../../pruebas/hemograma-y-formula-leucocitaria/) automático detecta una alarma (blastos sospechosos, linfocitos atípicos, células inmaduras), el laboratorio hace un frotis. Los **analizadores de morfología digital** fotografían automáticamente las células a gran aumento y un algoritmo las **preclasifica** (neutrófilo, linfocito, blasto…). El técnico o el hematólogo revisa en pantalla y **corrige o valida** cada célula. La revisión del Consejo Internacional de Normalización en Hematología (**ICSH**, Kratz y colaboradores, 2019) concluyó que:

- Preclasifican bien los leucocitos maduros normales, con alta concordancia con el recuento manual.
- Son menos fiables con células **raras o patológicas** (blastos, promielocitos, células plasmáticas, linfocitos atípicos) y con morfología de hematíes y plaquetas, por lo que la **revisión humana es obligatoria**.
- Mejoran la trazabilidad (las imágenes se guardan), permiten la **consulta a distancia** y la formación.

### Otras aplicaciones de rutina

- **Reglas y algoritmos de validación** del hemograma que deciden qué muestras necesitan frotis.
- Software de **citometría de flujo** que agrupa poblaciones automáticamente, útil en el estudio de [enfermedad residual medible](../enfermedad-residual-medible-para-decidir-tratamientos/).
- Ayudas a la **cariotipación** que ordenan cromosomas en las metafases.

## Lo que muestra la investigación

| Aplicación | Estudio de referencia | Hallazgo principal | Madurez |
|---|---|---|---|
| Reconocer blastos de LMA en sangre periférica | Matek y colaboradores, *Nature Machine Intelligence*, 2019 (más de 18.000 imágenes de células) | Clasificación de leucocitos y blastos a nivel de expertos | Investigación avanzada |
| Clasificar células de médula ósea | Matek y colaboradores, *Blood*, 2021 (más de 170.000 células de casi 1.000 pacientes, base pública) | Alta precisión en 21 categorías celulares; peor en las raras | Validación |
| Sospechar LPA en el frotis | Sidhom y colaboradores, *npj Precision Oncology*, 2021 | Distinguió la [leucemia promielocítica aguda](../../oncologia/leucemia-promielocitica-aguda/) de otras LMA a partir de imágenes | Investigación |
| Predecir mutación *NPM1* en LMA | Eckardt y colaboradores, *Leukemia*, 2022 | Detectó LMA y predijo el estado de *NPM1* en aspirados con buena precisión | Investigación |
| Morfología y genética en SMD | Nagata y colaboradores, *Blood*, 2020 | Las mutaciones dejan «huellas» morfológicas reconocibles por aprendizaje automático | Investigación |
| Anemia por fotos del móvil | Mannino y colaboradores, *Nature Communications*, 2018 | Estimó la hemoglobina por el color de las uñas, con un error de unos ±2-2,5 g/dL | Prueba de concepto |
| Biopsia de médula digitalizada | Varios grupos, 2020-2025 | Celularidad, fibrosis y megacariocitos en [neoplasias mieloproliferativas](../../oncologia/neoplasias-mieloproliferativas-vision-general/) | Investigación |

Dos ideas destacan. La primera: la IA puede **priorizar** casos. Una sospecha de [leucemia promielocítica aguda](../../urgencias/leucemia-promielocitica-aguda-urgencia/), que es una urgencia por su coagulopatía, podría avisar al hematólogo de guardia en minutos. La segunda: algunos modelos «ven» en la forma de las células información genética que el ojo humano no percibe, lo que abre la puerta a **orientar** estudios moleculares (nunca a sustituirlos).

Otros campos activos son la detección de **parásitos de la malaria**, de **drepanocitos** en zonas sin laboratorio (ver [drepanocitosis](../../enfermedades/drepanocitosis/)), el análisis de patrones del hemograma para detectar precozmente neoplasias y los **modelos de lenguaje** que resumen historias o informes, todavía sin validación clínica suficiente en hematología.

## Límites y riesgos

| Riesgo | Por qué ocurre | Cómo se mitiga |
|---|---|---|
| **Sesgo de entrenamiento** | Modelos entrenados con un solo centro, tinción o escáner | Validación externa multicéntrica, recalibración local |
| **Células raras** | Pocos ejemplos de blastos atípicos, mastocitos, células de linfoma | Revisión humana obligatoria de toda alarma |
| **«Caja negra»** | No se sabe en qué se fija la red | Mapas de atención, explicabilidad, auditoría |
| **Sesgo de automatización** | El profesional tiende a aceptar la propuesta de la máquina | Formación, controles ciegos, indicadores de calidad |
| **Deriva con el tiempo** | Cambian reactivos, equipos o población | Vigilancia poscomercialización y control externo |
| **Privacidad** | Imágenes y datos clínicos sensibles | Reglamento General de Protección de Datos, anonimización |

**Importante**: ningún sistema actual **diagnostica por sí solo** una leucemia o un síndrome mielodisplásico. El diagnóstico sigue las clasificaciones de la OMS 2022 y el ICC 2022, que integran morfología, inmunofenotipo, citogenética, genética molecular y clínica (ver [clasificaciones de la OMS y del ICC](../../oncologia/clasificaciones-de-la-oms-y-del-icc-como-se-ordenan-las-neoplasias-hematologicas/)). La IA es una **segunda lectura** y una ayuda para priorizar.

## Regulación

- En la **Unión Europea**, el software que contribuye a un diagnóstico es un **producto sanitario de diagnóstico in vitro** (Reglamento (UE) 2017/746, IVDR, aplicable desde mayo de 2022 con periodos transitorios) y necesita marcado CE.
- El **Reglamento de Inteligencia Artificial** (Reglamento (UE) 2024/1689) considera de **alto riesgo** los sistemas de IA que son productos sanitarios: exige gestión de riesgos, calidad de los datos, documentación, supervisión humana y transparencia. Sus obligaciones se aplican de forma escalonada entre 2025 y 2027.
- En **Estados Unidos**, la FDA autoriza estos programas como dispositivos médicos; en el **Reino Unido**, la MHRA, y el NICE evalúa algunas tecnologías digitales.

## Qué supone para pacientes y atención primaria

- **Para el paciente**: más rapidez en algunos resultados y frotis revisados con imágenes archivadas. No cambia la preparación ni la extracción.
- **Para atención primaria**: el informe del hemograma puede incluir comentarios de morfología generados con apoyo digital, pero los criterios de derivación no cambian: **blastos en sangre periférica**, **pancitopenia no explicada** o **hiperleucocitosis** se derivan **de forma urgente**; la anemia o la linfocitosis aisladas, según la clínica (ver [hematología, laboratorio, enfermería y atención primaria](../../la-sangre/hematologia-laboratorio-enfermeria-y-atencion-primaria-quien-hace-que/) y [pancitopenia](../../enfermedades/pancitopenia/)).
- **Desinformación**: las aplicaciones que prometen «analizar tu sangre» con una foto o una gota no sustituyen a un análisis de laboratorio acreditado.

**Señales de alarma**: un resultado digital normal no tranquiliza si hay síntomas. Consulta en horas o días ante palidez y cansancio intensos, petequias o moratones sin golpe, fiebre persistente o ganglios que crecen; acude a urgencias o llama al **112** si hay sangrado que no se detiene o fiebre ≥ 38 °C con neutropenia conocida.

## Qué falta por saber

- **Ensayos prospectivos** que midan resultados clínicos (tiempo hasta el diagnóstico, errores evitados, coste), no solo precisión en imágenes seleccionadas.
- Si los modelos funcionan igual en **niños**, en poblaciones diversas y con morfologías poco frecuentes.
- Cómo integrar imagen, citometría y genética en modelos **multimodales** que ayuden a clasificar según la OMS y el ICC.
- Cómo formar a los futuros citólogos para que no pierdan destreza (el riesgo de **«descualificación»**).
- Cómo se reparte la **responsabilidad** entre fabricante, laboratorio y profesional.

## Fuentes

1. Kratz A, Lee SH, Zini G, et al. Digital morphology analyzers in hematology: ICSH review and recommendations. *Int J Lab Hematol*. 2019;41:437-447.
2. Matek C, Schwarz S, Spiekermann K, Marr C. Human-level recognition of blast cells in acute myeloid leukaemia with convolutional neural networks. *Nat Mach Intell*. 2019;1:538-544.
3. Matek C, Krappe S, Münzenmayer C, Haferlach T, Marr C. Highly accurate differentiation of bone marrow cell morphologies using deep neural networks on a large image data set. *Blood*. 2021;138:1917-1927.
4. Sidhom JW, Siddarthan IJ, Lai BS, et al. Deep learning for diagnosis of acute promyelocytic leukemia via recognition of genomically imprinted morphologic features. *NPJ Precis Oncol*. 2021;5:38.
5. Eckardt JN, Middeke JM, Riechert S, et al. Deep learning detects acute myeloid leukemia and predicts NPM1 mutation status from bone marrow smears. *Leukemia*. 2022;36:111-118.
6. Nagata Y, Zhao R, Awada H, et al. Machine learning demonstrates that somatic mutations imprint invariant morphologic features in myelodysplastic syndromes. *Blood*. 2020;136:2249-2262.
7. Mannino RG, Myers DR, Tyburski EA, et al. Smartphone app for non-invasive detection of anemia using only patient-sourced photos. *Nat Commun*. 2018;9:4924.
8. Khoury JD, Solary E, Abla O, et al. The 5th edition of the WHO Classification of Haematolymphoid Tumours: myeloid and histiocytic/dendritic neoplasms. *Leukemia*. 2022;36:1703-1719.
9. Arber DA, Orazi A, Hasserjian RP, et al. International Consensus Classification of myeloid neoplasms and acute leukemias. *Blood*. 2022;140:1200-1228.
10. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, por el que se establecen normas armonizadas en materia de inteligencia artificial. *Diario Oficial de la Unión Europea*, 12 de julio de 2024.
11. Reglamento (UE) 2017/746 sobre los productos sanitarios para diagnóstico in vitro (IVDR). *Diario Oficial de la Unión Europea*, 2017.
