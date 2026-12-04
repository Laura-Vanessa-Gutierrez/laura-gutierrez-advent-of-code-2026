from pathlib import Path
import sys

def argumentos() -> Path:
    if len(sys.argv) != 2:
        print("Tienes que indicar la ruta del archivo")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    if not ruta.is_file():
        print("Debes pasar la ruta de un archivo valido")
        sys.exit(1)

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input esta vacio")
        sys.exit(1)

    return ruta

def calcular_distancia(ruta: Path):
    """
    Lo primero que haremos será leer lo que 
    contiene nuestro archivo input.
    """ 
    with open(ruta, "r", encoding="utf-8") as f:
        programa = f.read().strip()

    """
    Luego crearemos una lista con los 6 colores 
    en orden.
    """
    colores = ["r", "o", "y", "g", "b", "v"]
    
    """
    Por lo que luego crearíamos dos variables auxiliares
    para que el robot empiece en la posición 0 que es la
    r y el total de los pasos que dará.
    """
    posicion = 0
    total_pasos = 0

    """
    Así que recorremos cada letra que nos pide el programa
    """
    for letra_buscada in programa:
        
        """
        Y como máximo colocamos que puede dar 6 pasos de la 
        lista de colores que tenemos, para que después pueda 
        encontrar el siguiente color.
        """
        for paso in range(6):
            posicion = posicion + 1
            total_pasos = total_pasos + 1
            
            """
            Si llega al final de la lista que es el rango que 
            pusimos, volveríamos al principio que sería la 
            posición 0 que es la r.
            """
            if posicion == 6:
                posicion = 0
                
            """
            Y si el color en el que estamos ya es el que 
            buscábamos ya dejaríamos de avanzar.
            """
            if colores[posicion] == letra_buscada:
                break

    print(total_pasos)

if __name__ == "__main__":
    ruta = argumentos()
    calcular_distancia(ruta)