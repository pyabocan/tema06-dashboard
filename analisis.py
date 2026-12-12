"""Funciones reutilizables: lógica analítica separada de la interfaz."""
import pandas as pd
import plotly.express as px


def filtrar(df, continente, anio, busqueda=''):
    """Selecciona un año, continente y texto literal del nombre del país."""
    resultado = df[df['anio'] == anio]
    if continente != 'Todos':
        resultado = resultado[resultado['continente'] == continente]
    if busqueda.strip():
        resultado = resultado[resultado['pais'].str.contains(busqueda.strip(), case=False, regex=False)]
    return resultado.copy()


def indicadores(df):
    """Una fila por país y año; el promedio no está ponderado por población."""
    return df['pais'].nunique(), int(df['poblacion'].sum()), df['esperanza_vida'].mean()


def grafico_barras(df):
    top = df.nlargest(10, 'esperanza_vida').sort_values('esperanza_vida')
    return px.bar(top, x='esperanza_vida', y='pais', orientation='h',
                  labels={'esperanza_vida':'Esperanza de vida (años)', 'pais':'País'},
                  title='Hasta 10 países con mayor esperanza de vida',
                  range_x=[0, max(85, top['esperanza_vida'].max()+5)])


def grafico_dispersion(df):
    return px.scatter(df, x='pib_per_capita', y='esperanza_vida',
                      size='poblacion', color='continente', hover_name='pais', log_x=True,
                      labels={'pib_per_capita':'PIB per cápita (USD, escala log)',
                              'esperanza_vida':'Esperanza de vida (años)', 'continente':'Continente',
                              'poblacion':'Población'},
                      title='PIB per cápita y esperanza de vida')


def grafico_linea(df, pais):
    historia = df[df['pais'] == pais].sort_values('anio')
    return px.line(historia, x='anio', y='esperanza_vida', markers=True,
                   labels={'anio':'Año', 'esperanza_vida':'Esperanza de vida (años)'},
                   title=f'Evolución histórica: {pais} (1952–2007)')
