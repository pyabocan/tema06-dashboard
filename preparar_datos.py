"""Genera el CSV de trabajo a partir del dataset histórico Gapminder de Plotly."""
from pathlib import Path
import pandas as pd
import plotly.express as px

RUTA = Path(__file__).resolve().parent / 'data' / 'gapminder.csv'

def preparar_datos():
    df = px.data.gapminder().rename(columns={
        'country':'pais', 'continent':'continente', 'year':'anio',
        'lifeExp':'esperanza_vida', 'pop':'poblacion', 'gdpPercap':'pib_per_capita'})
    df = df[['pais','continente','anio','esperanza_vida','poblacion','pib_per_capita']].copy()
    df = df.drop_duplicates(subset=['pais','anio']).dropna()
    assert (df[['esperanza_vida','poblacion','pib_per_capita']] > 0).all().all()
    RUTA.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(RUTA, index=False)
    return df

if __name__ == '__main__':
    datos = preparar_datos()
    print(f'{len(datos):,} registros guardados en {RUTA}')
