from pathlib import Path
import sys


def argumentos() -> Path:
    if len(sys.argv) != 2:
        print("Indica la ruta del archivo")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    if not ruta.is_file():
        print("Tienes que pasar la ruta de un archivo válido")
        sys.exit(1)

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input está vacío")
        sys.exit(1)

    return ruta


def contar_cuadrados(ruta: Path):
    """
    Lo primero que haremos será leer el archivo y separar
    el mapa por líneas para tener una lista con todas las filas.
    """
    with open(ruta, "r", encoding="utf-8") as f:
        mapa = f.read().strip().splitlines()

    """
    Luego guardaremos cuántas filas y cuántas columnas tiene
    nuestro mapa, y crearemos el contador de los cuadrados.
    """
    alto = len(mapa)
    ancho = len(mapa[0])
    total_cuadrados = 0

    """
    Por lo que recorreremos cada fila y cada columna buscando un árbol
    que pueda ser la esquina de arriba a la izquierda de un cuadrado.
    """
    for fila in range(alto):
        for columna in range(ancho):

            """
            Y si en esta casilla hay un árbol, probaremos todos los
            tamaños del cuadrado posibles sin salirnos del mapa.
            """
            if mapa[fila][columna] == "#":
                for lado in range(1, ancho):

                    """
                    Así que comprobamos que el cuadrado no se salga 
                    por abajo ni por la derecha del mapa.
                    """
                    if fila + lado < alto and columna + lado < ancho:

                        """
                        Y ya miraríamos si las otras tres esquinas del cuadrado
                        también tienen un árbol para poder contarlo.
                        """
                        arriba_derecha = mapa[fila][columna + lado]
                        abajo_izquierda = mapa[fila + lado][columna]
                        abajo_derecha = mapa[fila + lado][columna + lado]

                        if arriba_derecha == "#" and abajo_izquierda == "#" and abajo_derecha == "#":
                            total_cuadrados = total_cuadrados + 1

    print(total_cuadrados)


if __name__ == "__main__":
    ruta = argumentos()
    contar_cuadrados(ruta)