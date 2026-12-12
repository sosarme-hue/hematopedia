# Hematopedia

Código fuente de [hematopedia.com](https://hematopedia.com), enciclopedia bilingüe (castellano e inglés) de hematología y hemoterapia de la red Medpedia.

- Rama `main`: la web generada (`dist/`), que Hostinger despliega en `public_html`.
- Rama `claude/project-thread-9j48zy`: el código fuente (generador `build.py` y `build_extra.py`, fichas en `src/`, estilos en `assets/`, herramientas en `tools/`).
- Generar: `pip install markdown pillow` y `python3 build.py` (escribe `dist/`). Comprobar fichas: `python3 tools/check.py`. Publicar: `bash tools/publicar-hem.sh "mensaje"`.
- Guía de redacción: `GUIA.md`. Catálogo de fichas: `CATALOGO.txt` (se genera con `tools/catalogo_hem.py`).
