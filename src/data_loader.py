# src/data_loader.py
# Módulo para cargar y preparar los datos del dataset

import pandas as pd

from quality_score import aplicar_score_calidad

# Orden canónico de las etapas de muestreo para garantizar orden estable
ORDEN_ETAPAS = {"Inicio": 0, "Mitad": 1, "Final": 2}


def cargar_datos(ruta):
    """
    Carga el archivo CSV y prepara las columnas básicas.
    Retorna un DataFrame listo para usar.

    Sorts by fecha_muestra and then by etapa_muestreo
    (Inicio → Mitad → Final) to guarantee stable, deterministic
    row ordering within each colada.
    """
    df = pd.read_csv(ruta)

    df["fecha_muestra"] = pd.to_datetime(df["fecha_muestra"])

    df["_orden_etapa"] = df["etapa_muestreo"].map(ORDEN_ETAPAS)
    df = df.sort_values(["fecha_muestra", "_orden_etapa"]).reset_index(drop=True)
    df = df.drop(columns=["_orden_etapa"])

    return df


def aplicar_norma(df):
    """
    Aplica la evaluación de la norma a todo el DataFrame.
    Agrega 3 columnas nuevas con los resultados.

    Delegates to quality_score.aplicar_score_calidad which uses the
    same underlying calcular_score_calidad logic.
    """
    return aplicar_score_calidad(df)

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
