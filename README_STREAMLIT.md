# EduJuegos EF en Streamlit

Este paquete permite subir la app **EduJuegos EF** a Streamlit sin modificar el HTML original.

## Archivos incluidos

- `app.py`: envoltorio mínimo de Streamlit.
- `EduJuegos.html`: la app original, copiada sin modificar.
- `requirements.txt`: dependencia mínima para ejecutar Streamlit.
- `.streamlit/config.toml`: configuración básica visual.
- `MANIFEST.json`: hashes de comprobación.

## Ejecutar en local

1. Instala dependencias:

```bash
pip install -r requirements.txt
```

2. Ejecuta la app:

```bash
streamlit run app.py
```

3. Abre la URL local que indique Streamlit.

## Subir a Streamlit Community Cloud

Sube estos archivos a un repositorio:

```text
app.py
EduJuegos.html
requirements.txt
.streamlit/config.toml
MANIFEST.json
```

Después, en Streamlit Community Cloud, selecciona `app.py` como archivo principal.

## Nota importante

La funcionalidad de EduJuegos no se ha reprogramado ni modificado. Streamlit solo actúa como contenedor para mostrar el HTML.

- Los datos siguen integrados en `EduJuegos.html`.
- No se añade conexión externa para los juegos.
- No se cambia la lógica de filtros, fichas, impresión, sesiones ni exportación.
- Si se ejecuta en Streamlit Cloud, el acceso a la web de Streamlit requiere internet, pero la app no depende de APIs externas para funcionar.

## Hash de comprobación

HTML original incluido:

```text
SHA256: e02b0a81f0e4132cb655598664b1c5b9a2946e07b7d65c1bbec1cd9bc60db940
```

Generado: 2026-05-04
