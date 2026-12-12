# Tema 6 · Explorador de desarrollo humano
Laboratorio CIBERTEC. Datos históricos de Gapminder (1952–2007) incluidos en Plotly; no representan el presente. Fuente: https://plotly.com/python-api-reference/generated/plotly.data.html

## Inicio rápido (Windows, PowerShell)
Abra esta carpeta en VS Code. Recomendado Python 3.12 o 3.13.
```
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt ipykernel
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Abra el notebook y seleccione el kernel `.venv`. El CSV viene incluido; se puede regenerar con `.\.venv\Scripts\python.exe preparar_datos.py`. En macOS/Linux use `.venv/bin/python`.

## Publicación
Suba app.py, analisis.py, preparar_datos.py, requirements.txt, README.md, .gitignore y data/gapminder.csv a GitHub. Community Cloud: seleccione repositorio, rama y app.py. Render: Web Service Python; build `pip install -r requirements.txt`; start `python -m streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true`.

No suba credenciales ni .venv. El dashboard usa un CSV histórico fijo y no necesita API key. El notebook incluye los pasos y pruebas. No es necesario desplegar en ambas plataformas.
