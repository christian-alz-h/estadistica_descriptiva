def media(datos):
    return sum(datos) / len(datos)


def mediana(datos):
    datos_ordenados = sorted(datos)
    n = len(datos_ordenados)
    mitad = n // 2

    if n % 2 == 0:
        return (datos_ordenados[mitad - 1] + datos_ordenados[mitad]) / 2
    else:
        return datos_ordenados[mitad]


def desviacion_mediana_absoluta(datos):
    med = mediana(datos)
    desviaciones = [abs(x - med) for x in datos]
    return mediana(desviaciones)


def moda(datos):
    frecuencias = {}
    for x in datos:
        frecuencias[x] = frecuencias.get(x, 0) + 1

    max_frecuencia = max(frecuencias.values())
    modas = [x for x, f in frecuencias.items() if f == max_frecuencia]

    if len(modas) == len(frecuencias):
        return None  # no hay moda
    return modas


def rango(datos):
    return max(datos) - min(datos)


def varianza(datos):
    mu = media(datos)
    return sum((x - mu) ** 2 for x in datos) / len(datos)


def desviacion_estandar(datos):
    return varianza(datos) ** 0.5


def percentil(datos, p):
    datos_ordenados = sorted(datos)
    k = (len(datos_ordenados) - 1) * p / 100
    f = int(k)
    c = f + 1

    if c >= len(datos_ordenados):
        return datos_ordenados[f]

    return datos_ordenados[f] + (k - f) * (datos_ordenados[c] - datos_ordenados[f])


def rango_intercuartilico(datos):
    q1 = percentil(datos, 25)
    q3 = percentil(datos, 75)
    return q3 - q1


def covarianza(x, y):
    if len(x) != len(y):
        raise ValueError("Las listas deben tener la misma longitud")

    mx = media(x)
    my = media(y)

    return sum((x[i] - mx) * (y[i] - my) for i in range(len(x))) / len(x)


def correlacion(x, y):
    cov = covarianza(x, y)
    sx = desviacion_estandar(x)
    sy = desviacion_estandar(y)

    if sx == 0 or sy == 0:
        return 0

    return cov / (sx * sy)
