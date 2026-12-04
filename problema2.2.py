from pathlib import Path
import sys


def argumentos() -> Path:
    if len(sys.argv) != 2:
        print("Indica la ruta del archivo.")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    if not ruta.is_file():
        print("Tienes que pasar la ruta de un archivo válido.")
        sys.exit(1)

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input está vacío.")
        sys.exit(1)

    return ruta


def calcular_distancia(ruta: Path):
    """
    Lo primero que haremos será leer lo que contiene nuestro
    archivo input y pasarlo a una lista para ir borrando
    las letras que ya hayamos terminado de recorrer.
    """
    with open(ruta, "r", encoding="utf-8") as f:
        programa = f.read().strip()

    bolsa_letras = list(programa)

    """
    Luego crearemos una lista con los 6 colores en orden.
    """
    colores = ["r", "o", "y", "g", "b", "v"]

    """
    Y crearemos nuestras dos variables para empezar en la 
    posición 0 que es la r y la otra variable para ir 
    sumando el total de pasos que dará.
    """
    posicion = 0
    total_pasos = 0

    """
    Por lo que haremos un bucle para recorrer el tamaño 
    de nuestro archivo.
    """
    for turno in range(len(programa)):

        """
        Y probaremos primero desde el salto más largo que puede
        dar que son 6 pasos hasta el más corto que es 1 paso.
        """
        for pasos in [6, 5, 4, 3, 2, 1]:
            nueva_posicion = posicion + pasos

            """
            Como solo tenemos 6 colores que son del 0 al 5, si el número
            se pasa, le restamos 6 para volver al principio de la lista.
            """
            if nueva_posicion >= 6:
                nueva_posicion = nueva_posicion - 6

            color_buscado = colores[nueva_posicion]

            """
            Y si ese color todavía está en nuestra bolsita de letras,
            avanzaremos hasta ahí, sumaremos los pasos, luego lo 
            borraremos de la bolsa y ya detendríamos este turno.
            """
            if color_buscado in bolsa_letras:
                posicion = nueva_posicion
                total_pasos = total_pasos + pasos
                bolsa_letras.remove(color_buscado)
                break

    print(total_pasos)


if __name__ == "__main__":
    ruta = argumentos()
    calcular_distancia(ruta)