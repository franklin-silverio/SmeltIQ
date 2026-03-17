# src/standards_checker.py
# Norma oficial Aleación 6065 - Rangos aceptados por elemento

NORMA_6065 = {
    "%Si": (0.60, 0.90),
    "%Fe": (None, 0.35),
    "%Cu": (None, 0.10),
    "%Mn": (0.50, 0.80),
    "%Mg": (0.80, 1.20),
    "%Cr": (None, 0.05),
    "%Zn": (None, 0.15),
    "%Ti": (None, 0.10),
}

def verificar_elemento(nombre, valor):
    """
    Verifica si un elemento cumple el rango de la norma.
    Retorna True si cumple, False si no cumple.
    """
    if nombre not in NORMA_6065:
        return True  # Si no está en la norma, se ignora

    minimo, maximo = NORMA_6065[nombre]

    if minimo is not None and valor < minimo:
        return False
    if maximo is not None and valor > maximo:
        return False

    return True

def evaluar_colada(fila):
    """
    Evalúa una fila completa del DataFrame.
    Retorna un diccionario con el resultado de la evaluación.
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
        "score_calidad": score_calidad
    }