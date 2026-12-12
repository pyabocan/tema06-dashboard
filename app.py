"""Data App de ejemplo para el Tema 6. Ejecutar: python -m streamlit run app.py"""
from pathlib import Path
from time import perf_counter
import pandas as pd
import streamlit as st
from analisis import filtrar, indicadores, grafico_barras, grafico_dispersion, grafico_linea

# 1. Configuración y jerarquía visual.
st.set_page_config(page_title='Explorador Gapminder', page_icon='🌎', layout='wide')
st.title('🌎 Explorador de desarrollo humano')
st.caption('Gapminder · datos históricos 1952–2007 · no es información actual')
RUTA = Path(__file__).resolve().parent / 'data' / 'gapminder.csv'

# 2. Cargar datos una vez por clave de caché (o tras vencer el TTL).
@st.cache_data(ttl=600, show_spinner=False)
def cargar_datos(ruta, version_archivo):
    return pd.read_csv(ruta)

if not RUTA.is_file():
    st.error('No se encontró data/gapminder.csv. Ejecute preparar_datos.py antes de iniciar.')
    st.stop()
try:
    inicio = perf_counter()
    with st.spinner('Cargando datos históricos...'):
        df = cargar_datos(str(RUTA), RUTA.stat().st_mtime_ns)
    segundos = perf_counter() - inicio
except (OSError, ValueError, pd.errors.ParserError):
    st.error('No fue posible leer el CSV. Revise el archivo y vuelva a intentarlo.')
    st.stop()

# 3. Controles agrupados: aplicar todos los cambios con un solo envío.
with st.sidebar:
    st.header('Filtros')
    with st.form('filtros'):
        continente = st.selectbox('Continente', ['Todos'] + sorted(df['continente'].unique().tolist()))
        anio = st.select_slider('Año de comparación', options=sorted(df['anio'].unique().tolist()), value=2007)
        busqueda = st.text_input('Buscar país (nombre en inglés)', placeholder='Peru, Chile...')
        st.form_submit_button('Aplicar filtros')
    st.caption('Los nombres de los países conservan la nomenclatura del dataset original.')

# 4. Todos los indicadores y gráficos comparativos usan el mismo subconjunto.
seleccion = filtrar(df, continente, anio, busqueda)
st.subheader(f'Resumen de {anio} · {continente}')
if seleccion.empty:
    st.warning('No hay registros para estos filtros. Cambie la búsqueda y pulse Aplicar filtros.')
    st.stop()

paises, poblacion, promedio = indicadores(seleccion)
c1, c2, c3 = st.columns(3)
c1.metric('Países incluidos', f'{paises:,}')
c2.metric('Población representada', f'{poblacion:,}')
c3.metric('Esperanza de vida media', f'{promedio:.1f} años')
st.caption('Promedio simple entre países (no ponderado). Población solo de los países incluidos.')

# 5. Cada visualización responde a una pregunta.
tab1, tab2 = st.tabs(['Comparación del año', 'Evolución histórica'])
with tab1:
    izquierda, derecha = st.columns(2)
    izquierda.plotly_chart(grafico_barras(seleccion), width='stretch')
    derecha.plotly_chart(grafico_dispersion(seleccion), width='stretch')
    st.info('La asociación visual entre PIB y esperanza de vida no demuestra causalidad.')
with tab2:
    opciones = sorted(seleccion['pais'].unique().tolist())
    pais = st.selectbox('País para explorar su historia', opciones, index=opciones.index('Peru') if 'Peru' in opciones else 0)
    st.plotly_chart(grafico_linea(df, pais), width='stretch')
    st.caption('Esta pestaña muestra todos los años disponibles del país, no solo el año seleccionado.')

# 6. Detalle opcional y pequeña medición de rendimiento.
with st.expander('Ver datos filtrados'):
    if st.checkbox('Mostrar tabla de datos', key='ver_tabla'):
        st.dataframe(seleccion, hide_index=True, width='stretch')
with st.expander('Diagnóstico técnico y fuente'):
    st.write(f'Tiempo de llamada a carga (incluye caché): {segundos*1000:.2f} ms')
    st.write(f'Memoria estimada del DataFrame: {df.memory_usage(deep=True).sum()/1024:.1f} KiB')
    if st.button('Limpiar caché de datos y recargar'):
        cargar_datos.clear()
        st.rerun()
    st.caption('El tiempo mide la carga en el servidor, no el tiempo total percibido en el navegador.')
    st.markdown('Fuente: [Gapminder, dataset incluido en Plotly](https://plotly.com/python-api-reference/generated/plotly.data.html).')
