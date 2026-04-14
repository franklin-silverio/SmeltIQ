# src/quality_score.py
# Module for calculating quality scores based on the 6065 alloy norm

import pandas as pd

from standards_checker import NORMA_6065, verificar_elemento


def calcular_score_calidad(fila):
    """
    Calculate the quality score for a single row (heat sample).

    The score is computed as the percentage of the 8 norm-controlled elements
    (%Si, %Fe, %Cu, %Mn, %Mg, %Cr, %Zn, %Ti) that fall within the
    official 6065 alloy specification ranges defined in NORMA_6065.

    Parameters
    ----------
    fila : pd.Series or dict
        A row containing at least the 8 element columns defined in NORMA_6065.

    Returns
    -------
    dict
        A dictionary with the following keys:
        - cumple_norma (bool): True if all 8 elements are within spec.
        - elementos_fuera (list[str]): Names of elements outside spec.
        - score_calidad (float): Percentage of elements within spec (0-100).
          Possible values: 0.0, 12.5, 25.0, 37.5, 50.0, 62.5, 75.0, 87.5, 100.0.
    """
    elementos_fuera = []
    total_elementos = len(NORMA_6065)
    elementos_cumple = 0

    for elemento in NORMA_6065:
        valor = fila[elemento]
        if verificar_elemento(elemento, valor):
            elementos_cumple += 1
        else:
            elementos_fuera.append(elemento)

    cumple_norma = len(elementos_fuera) == 0
    score_calidad = round((elementos_cumple / total_elementos) * 100, 2)

    return {
        "cumple_norma": cumple_norma,
        "elementos_fuera": elementos_fuera,
        "score_calidad": score_calidad,
    }


def aplicar_score_calidad(df):
    """
    Apply the quality score calculation to every row in the DataFrame.

    Adds three new columns to the DataFrame:
    - cumple_norma: whether the row meets the full norm
    - elementos_fuera: list of elements outside spec
    - score_calidad: quality score as a percentage (0-100)

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame with at least the 8 element columns from NORMA_6065.

    Returns
    -------
    pd.DataFrame
        The input DataFrame with three new columns added.
    """
    resultados = df.apply(calcular_score_calidad, axis=1)

    df["cumple_norma"] = resultados.apply(lambda x: x["cumple_norma"])
    df["elementos_fuera"] = resultados.apply(lambda x: x["elementos_fuera"])
    df["score_calidad"] = resultados.apply(lambda x: x["score_calidad"])

    return df


def comparar_scores(df_raw, df_procesado):
    """
    Compare recalculated quality scores from raw data against the existing
    processed scores to identify discrepancies.

    Parameters
    ----------
    df_raw : pd.DataFrame
        Raw spectrometry data with element columns.
    df_procesado : pd.DataFrame
        Processed data containing the existing score_calidad column.

    Returns
    -------
    pd.DataFrame
        A DataFrame containing only rows where the recalculated score differs
        from the existing score, with columns showing both values and the
        root cause of the mismatch.
    """
    resultados = df_raw.apply(calcular_score_calidad, axis=1)
    df_raw = df_raw.copy()
    df_raw["score_recalculado"] = resultados.apply(lambda x: x["score_calidad"])
    df_raw["score_existente"] = df_procesado["score_calidad"].values

    diferencias = df_raw[
        df_raw["score_recalculado"] != df_raw["score_existente"]
    ].copy()

    if len(diferencias) > 0:
        diferencias["diferencia"] = (
            diferencias["score_recalculado"] - diferencias["score_existente"]
        )

    columnas = [
        "id_colada",
        "etapa_muestreo",
        "score_recalculado",
        "score_existente",
        "diferencia",
    ]
    return diferencias[columnas] if len(diferencias) > 0 else pd.DataFrame(columns=columnas)
