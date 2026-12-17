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


def calcular_instrucciones(ruta: Path):
    """
    Lo primero que haremos será leer el archivo y separar
    el texto por líneas para tener una lista con todos 
    los códigos y eliminar los espacios que sobren.
    """
    with open(ruta, "r", encoding="utf-8") as f:
        lista_codigos = f.read().strip().splitlines()

    """
    Luego crearemos un contador donde iremos sumando 
    el tamaño del sello más corto de cada código.
    """
    total_instrucciones = 0

    """
    Y ya recorreríamos uno a uno todos los códigos 
    de la lista.
    """
    for codigo_actual in lista_codigos:
        largo_codigo = len(codigo_actual)

        """
        Así que iríamos probando desde el sello de 1 letra hasta el 
        largo del código, para que cada vez que probemos un tamaño 
        nuevo en cada vuelta, podamos crear el sello vacío con sus 
        "?", y en el que empezaríamos desde el primer hueco y donde 
        asumiríamos que de momento el sello funciona bien.
        """
        for tamano_sello in range(1, largo_codigo + 1):
            sello = ["?"] * tamano_sello
            hueco_actual = 0
            sirve = True

            """
            Ahora iremos leyendo cada letra del código una por una y 
            si no es una interrogación, miraríamos el hueco del sello 
            en el que estamos actualmente, en el que si está vacío que
            estaría de esta forma "?" ya guardaríamos ahí la letra, 
            pero si ya tenía otra letra diferente entonces pondríamos 
            que el sello no nos sirve.
            """
            for letra in codigo_actual:
                if letra != "?":
                    if sello[hueco_actual] == "?":
                        sello[hueco_actual] = letra
                    elif sello[hueco_actual] != letra:
                        sirve = False

                """
                Después de mirar esa letra, pasamos al siguiente hueco 
                del sello donde le sumaremos 1 al contador, y si ya 
                llegamos al último hueco y nos salimos del tamaño pues
                reiniciaríamos el contador a cero para volver a empezar 
                desde el primer hueco.
                """
                hueco_actual = hueco_actual + 1
                if hueco_actual == tamano_sello:
                    hueco_actual = 0

            """
            Al terminar de revisar el código, como vamos probando del sello 
            más pequeño al más grande, en cuanto encontremos el primero 
            que nos sirve lo sumamos a nuestro total y salimos del bucle 
            porque ya no hace falta seguir probando.
            """
            if sirve:
                total_instrucciones = total_instrucciones + tamano_sello
                break

    print(total_instrucciones)


if __name__ == "__main__":
    ruta = argumentos()
    calcular_instrucciones(ruta)