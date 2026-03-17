# src/data_loader.py
# Módulo para cargar y preparar los datos del dataset

import pandas as pd


def cargar_datos(ruta):
    """
    Carga el archivo CSV y prepara las columnas básicas.
    Retorna un DataFrame listo para usar.
    """
    df = pd.read_csv(ruta)

    df["fecha_muestra"] = pd.to_datetime(df["fecha_muestra"])

    df = df.sort_values("fecha_muestra").reset_index(drop=True)

    return df


from standards_checker import evaluar_colada


def aplicar_norma(df):
    """
    Aplica la evaluación de la norma a todo el DataFrame.
    Agrega 3 columnas nuevas con los resultados.
    """
    resultados = df.apply(evaluar_colada, axis=1)

    df["cumple_norma"] = resultados.apply(lambda x: x["cumple_norma"])
    df["elementos_fuera"] = resultados.apply(lambda x: x["elementos_fuera"])
    df["score_calidad"] = resultados.apply(lambda x: x["score_calidad"])

    return df

def resumen_dataset(df):
    """
    Imprime un resumen básico del dataset cargado.
    """
    print("="*50)
    print("RESUMEN DEL DATASET")
    print("="*50)
    print(f"Total de registros:    {len(df)}")
    print(f"Total de coladas:      {df['id_colada'].nunique()}")
    print(f"Rango de fechas:       {df['fecha_muestra'].min()} → {df['fecha_muestra'].max()}")
    print(f"Turnos disponibles:    {sorted(df['turno'].unique())}")
    print(f"Hornos disponibles:    {sorted(df['horno'].unique())}")
    print(f"Etapas disponibles:    {sorted(df['etapa_muestreo'].unique())}")
    print("="*50)