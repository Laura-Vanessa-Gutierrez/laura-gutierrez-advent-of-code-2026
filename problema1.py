from pathlib import Path
import sys

def argumentos() -> Path:
    # Lo primero que comprobamos es que se pase un argumento
    if len(sys.argv) != 2:
        print("Falta la ruta del input")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    # Luego se comprueba que la ruta sea correcta
    if not ruta.is_file():
        print("Debes pasar la ruta de un archivo valido")
        sys.exit(1)

    # Y por último que el archivo no está vacío
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input esta vacio")
        sys.exit(1)

    return ruta

def identificadores_comunes(ruta: Path):
    repetidos = {}
    numero_final = 1
    with open(ruta, "r", encoding="utf-8") as f:
        for linea in f:
            numero = int(linea.strip())
            repetidos[numero] = repetidos.get(numero, 0) + 1
            
    ordenar = sorted(repetidos.items(), key=lambda item: item[1], reverse=True)

    for clave, valor in ordenar[:3]:
        numero_final *= clave
        
    print(numero_final)

"""
Primero llamamos a argumentos() para validar 
y poder obtener la ruta, y luego ya llamamos 
a la función
"""
if __name__ == "__main__":
    ruta = argumentos()
    identificadores_comunes(ruta)