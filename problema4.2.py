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


def calcular_instrucciones_totales(ruta: Path):
    """
    Lo que haremos será leer el archivo y separar
    el texto por líneas como en la primera parte 
    del ejercicio.
    """
    with open(ruta, "r", encoding="utf-8") as f:
        lista_codigos = f.read().strip().splitlines()

    """
    Después aquí iremos uniendo todas las líneas del 
    archivo para juntarlas en una sola cadena de 
    texto seguida.
    """
    codigo_completo = ""
    for linea in lista_codigos:
        codigo_completo = codigo_completo + linea

    """
    Posteriormente tendríamos que contar cuántas 
    letras tiene todo el código y crearíamos una 
    variable en false porque todavía no hemos 
    encontrado el sello más corto que nos sirve.
    """
    largo_codigo = len(codigo_completo)
    encontrado = False

    """
    Así que iríamos probando de uno en uno los tamaños del
    sello hasta el largo total del código, pero solo si aún
    no hemos encontrado ninguno que nos sirva.
    """
    for tamano_sello in range(1, largo_codigo + 1):
        if encontrado == False:

            """
            Por lo que cada vez que probamos un tamaño nuevo en 
            cada vuelta, crearíamos el sello vacío y lo iríamos 
            rellenando con sus "?", empezando desde el primer 
            hueco y donde también colocaremos que el sello 
            funciona bien de momento.
            """
            sello = []
            for i in range(tamano_sello):
                sello.append("?")

            hueco_actual = 0
            sirve = True

            """
            Ahora iremos leyendo cada letra del código una por una y,
            si no es una interrogación, miraríamos el hueco del sello
            en el que estamos actualmente y que si está vacío ya 
            guardaríamos ahí la letra, pero si ya tenía otra letra
            diferente entonces pondríamos que el sello no nos sirve.
            """
            for letra in codigo_completo:
                if letra != "?":
                    if sello[hueco_actual] == "?":
                        sello[hueco_actual] = letra
                    elif sello[hueco_actual] != letra:
                        sirve = False

                """
                Y ya pasaríamos al siguiente hueco del sello sumándole 1 
                y si ya hemos llegado al final, volveríamos al principio
                para repetirlo otra vez.
                """
                hueco_actual = hueco_actual + 1
                if hueco_actual == tamano_sello:
                    hueco_actual = 0

            """
            Al terminar de revisar el código, como vamos probando del
            sello más pequeño al más grande, en cuanto encontremos el
            primero que nos sirve lo mostramos por pantalla y ponemos
            encontrado a true para no seguir probando más tamaños.
            """
            if sirve:
                print(tamano_sello)
                encontrado = True


if __name__ == "__main__":
    ruta = argumentos()
    calcular_instrucciones_totales(ruta)