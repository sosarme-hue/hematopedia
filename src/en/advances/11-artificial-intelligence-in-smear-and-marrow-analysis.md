---
title: Artificial intelligence in smear and marrow analysis
desc: Neural networks already pre-classify white cells on blood films, recognise blasts and bone marrow cells and can even infer mutations from cell shape. What is in use, what is still research, its limits and how it is regulated in Europe and the UK.
img: noveda-inteligencia-artificial-en-
img_alt: Illustration of a microscope connected to a screen showing blood cells
img_pie: Artificial intelligence helps classify cells, but diagnosis remains the job of professionals.
health: si
grupo: Advances
rel: pruebas/frotis-de-sangre-periferica, pruebas/aspirado-y-biopsia-de-medula-osea, pruebas/hemograma-y-formula-leucocitaria, oncologia/leucemia-mieloide-aguda, oncologia/neoplasias-mielodisplasicas, la-sangre/hematologia-laboratorio-enfermeria-y-atencion-primaria-quien-hace-que
---
**In brief**

- **What it is:** The use of **machine learning** algorithms, mainly **convolutional neural networks**, to analyse digitised images of peripheral blood films, bone marrow aspirates and trephine biopsies, as well as flow cytometry and full blood count data.
- **What it has shown:** **Digital morphology analysers** have pre-classified white cells on blood films for years (reviewed by the ICSH in 2019). In research, models trained on tens or hundreds of thousands of cells recognise blasts and marrow cells with accuracy **comparable to expert morphologists** (Matek, 2019 and 2021) and can even suggest **acute promyelocytic leukaemia** or mutations such as ***NPM1*** from the image.
- **Current status:** Peripheral blood pre-classifiers are established in many laboratories, always with **validation by a professional**. Bone marrow systems are being validated or are in early implementation. In the EU they are in vitro diagnostic medical devices (IVDR) and **high-risk** systems under the Artificial Intelligence Act (2024).
- **What we still need to know:** Whether they improve clinical outcomes (faster diagnosis, fewer errors) in prospective studies, how they perform with populations and stains different from those used in training, and who is accountable for errors.

## Why the blood film and the marrow

The [peripheral blood film](../../pruebas/frotis-de-sangre-periferica/) and the [bone marrow aspirate](../../pruebas/aspirado-y-biopsia-de-medula-osea/) have been the basis of morphological diagnosis since Paul Ehrlich's day. But they have two well-known problems:

1. **Inter-observer variability**: two morphologists may disagree when counting blasts, assessing dysplasia (in [myelodysplastic neoplasms](../../oncologia/neoplasias-mielodisplasicas/) the dysplasia threshold is 10% of the cells of a lineage) or distinguishing reactive from atypical lymphocytes.
2. **Time and a shortage of experts**: a manual differential counts 100-200 cells; a marrow differential, 300-500. It takes years of training, and expert morphologists are few, especially outside large hospitals and at night.

Images of stained cells are also ideal material for computer vision: they can be standardised, they are plentiful and they have a "gold standard" (the integrated diagnosis with [immunophenotyping](../../pruebas/citometria-de-flujo-e-inmunofenotipo/), [cytogenetics](../../pruebas/citogenetica-y-fish/) and [molecular biology](../../pruebas/diagnostico-molecular-y-secuenciacion-masiva/)).

## What is already used in the laboratory

### Digital morphology analysers

When the automated [full blood count](../../pruebas/hemograma-y-formula-leucocitaria/) raises a flag (suspected blasts, atypical lymphocytes, immature cells), the laboratory makes a blood film. **Digital morphology analysers** automatically photograph the cells at high magnification and an algorithm **pre-classifies** them (neutrophil, lymphocyte, blast…). The biomedical scientist or haematologist reviews them on screen and **corrects or validates** each cell. The review by the International Council for Standardization in Haematology (**ICSH**; Kratz and colleagues, 2019) concluded that:

- They pre-classify normal mature white cells well, with high agreement with the manual count.
- They are less reliable with **rare or abnormal** cells (blasts, promyelocytes, plasma cells, atypical lymphocytes) and with red cell and platelet morphology, so **human review is mandatory**.
- They improve traceability (images are stored) and allow **remote review** and training.

### Other routine applications

- **Rules and validation algorithms** for the full blood count that decide which samples need a film.
- **Flow cytometry** software that clusters cell populations automatically, useful in [measurable residual disease](../enfermedad-residual-medible-para-decidir-tratamientos/) testing.
- **Karyotyping** aids that arrange chromosomes in metaphases.

## What research shows

| Application | Reference study | Main finding | Maturity |
|---|---|---|---|
| Recognising AML blasts in peripheral blood | Matek and colleagues, *Nature Machine Intelligence*, 2019 (more than 18,000 single-cell images) | Classification of white cells and blasts at expert level | Advanced research |
| Classifying bone marrow cells | Matek and colleagues, *Blood*, 2021 (more than 170,000 cells from almost 1,000 patients, public dataset) | High accuracy across 21 cell categories; poorer for rare ones | Validation |
| Suspecting APL on the film | Sidhom and colleagues, *npj Precision Oncology*, 2021 | Distinguished [acute promyelocytic leukaemia](../../oncologia/leucemia-promielocitica-aguda/) from other AML using images | Research |
| Predicting *NPM1* mutation in AML | Eckardt and colleagues, *Leukemia*, 2022 | Detected AML and predicted *NPM1* status from aspirates with good accuracy | Research |
| Morphology and genetics in MDS | Nagata and colleagues, *Blood*, 2020 | Mutations leave morphological "fingerprints" recognisable by machine learning | Research |
| Anaemia from smartphone photos | Mannino and colleagues, *Nature Communications*, 2018 | Estimated haemoglobin from fingernail colour, with an error of about ±2-2.5 g/dL | Proof of concept |
| Digitised marrow trephine | Several groups, 2020-2025 | Cellularity, fibrosis and megakaryocytes in [myeloproliferative neoplasms](../../oncologia/neoplasias-mieloproliferativas-vision-general/) | Research |

Two ideas stand out. First, AI can **prioritise** cases. A suspected [acute promyelocytic leukaemia](../../urgencias/leucemia-promielocitica-aguda-urgencia/), an emergency because of its coagulopathy, could alert the on-call haematologist within minutes. Second, some models "see" genetic information in cell shape that the human eye does not perceive, which opens the door to **guiding** molecular testing (never replacing it).

Other active fields include detecting **malaria parasites** and **sickled cells** where there is no laboratory (see [sickle cell disease](../../enfermedades/drepanocitosis/)), analysing full blood count patterns for early detection of blood cancers, and **large language models** that summarise records or reports, still without sufficient clinical validation in haematology.

## Limits and risks

| Risk | Why it happens | How it is mitigated |
|---|---|---|
| **Training bias** | Models trained on a single centre, stain or scanner | External multicentre validation, local recalibration |
| **Rare cells** | Few examples of atypical blasts, mast cells, lymphoma cells | Mandatory human review of every flag |
| **"Black box"** | It is unclear what the network attends to | Attention maps, explainability, audit |
| **Automation bias** | Professionals tend to accept the machine's proposal | Training, blinded controls, quality indicators |
| **Drift over time** | Reagents, instruments or population change | Post-market surveillance and external quality assessment |
| **Privacy** | Sensitive images and clinical data | GDPR (UK GDPR in the UK), anonymisation |

**Important**: no current system **diagnoses** leukaemia or myelodysplastic syndrome **on its own**. Diagnosis follows the WHO 2022 and ICC 2022 classifications, which integrate morphology, immunophenotype, cytogenetics, molecular genetics and clinical findings (see [WHO and ICC classifications](../../oncologia/clasificaciones-de-la-oms-y-del-icc-como-se-ordenan-las-neoplasias-hematologicas/)). AI is a **second reader** and a tool for prioritisation.

## Regulation

- In the **European Union**, software that contributes to a diagnosis is an **in vitro diagnostic medical device** (Regulation (EU) 2017/746, IVDR, applicable since May 2022 with transitional periods) and needs a CE mark.
- The **Artificial Intelligence Act** (Regulation (EU) 2024/1689) classes AI systems that are medical devices as **high risk**: it requires risk management, data quality, documentation, human oversight and transparency. Its obligations apply in stages between 2025 and 2027.
- In the **United States** the FDA authorises such software as medical devices; in the **United Kingdom** the MHRA regulates it, and NICE assesses some digital technologies.

## What it means for patients and primary care

- **For patients**: faster results in some cases and blood films reviewed with archived images. Preparation and blood sampling do not change.
- **For primary care**: the full blood count report may include morphology comments produced with digital support, but referral criteria do not change: **blasts in peripheral blood**, **unexplained pancytopenia** or **hyperleucocytosis** are referred **urgently**; isolated anaemia or lymphocytosis according to the clinical picture (see [haematology, laboratory, nursing and primary care](../../la-sangre/hematologia-laboratorio-enfermeria-y-atencion-primaria-quien-hace-que/) and [pancytopenia](../../enfermedades/pancitopenia/)).
- **Misinformation**: apps that promise to "analyse your blood" from a photo or a drop do not replace an accredited laboratory test.

**Warning signs**: a normal digital result is no reassurance if there are symptoms. Seek advice within hours or days for marked pallor and tiredness, petechiae or bruises without injury, persistent fever or growing lymph nodes; go to A&E or call **112 in Europe, 999 in the UK, or your local emergency number** for bleeding that will not stop or a fever of 38 °C or more with known neutropenia.

## What we still need to know

- **Prospective trials** measuring clinical outcomes (time to diagnosis, errors avoided, cost), not just accuracy on selected images.
- Whether models work equally well in **children**, in diverse populations and with uncommon morphologies.
- How to integrate image, flow cytometry and genetics into **multimodal** models that help classify according to WHO and ICC.
- How to train future morphologists so they do not lose skills (the risk of **"deskilling"**).
- How **accountability** is shared between manufacturer, laboratory and professional.

## Sources

1. Kratz A, Lee SH, Zini G, et al. Digital morphology analyzers in hematology: ICSH review and recommendations. *Int J Lab Hematol*. 2019;41:437-447.
2. Matek C, Schwarz S, Spiekermann K, Marr C. Human-level recognition of blast cells in acute myeloid leukaemia with convolutional neural networks. *Nat Mach Intell*. 2019;1:538-544.
3. Matek C, Krappe S, Münzenmayer C, Haferlach T, Marr C. Highly accurate differentiation of bone marrow cell morphologies using deep neural networks on a large image data set. *Blood*. 2021;138:1917-1927.
4. Sidhom JW, Siddarthan IJ, Lai BS, et al. Deep learning for diagnosis of acute promyelocytic leukemia via recognition of genomically imprinted morphologic features. *NPJ Precis Oncol*. 2021;5:38.
5. Eckardt JN, Middeke JM, Riechert S, et al. Deep learning detects acute myeloid leukemia and predicts NPM1 mutation status from bone marrow smears. *Leukemia*. 2022;36:111-118.
6. Nagata Y, Zhao R, Awada H, et al. Machine learning demonstrates that somatic mutations imprint invariant morphologic features in myelodysplastic syndromes. *Blood*. 2020;136:2249-2262.
7. Mannino RG, Myers DR, Tyburski EA, et al. Smartphone app for non-invasive detection of anemia using only patient-sourced photos. *Nat Commun*. 2018;9:4924.
8. Khoury JD, Solary E, Abla O, et al. The 5th edition of the WHO Classification of Haematolymphoid Tumours: myeloid and histiocytic/dendritic neoplasms. *Leukemia*. 2022;36:1703-1719.
9. Arber DA, Orazi A, Hasserjian RP, et al. International Consensus Classification of myeloid neoplasms and acute leukemias. *Blood*. 2022;140:1200-1228.
10. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). *Official Journal of the European Union*, 12 July 2024.
11. Regulation (EU) 2017/746 on in vitro diagnostic medical devices (IVDR). *Official Journal of the European Union*, 2017.
