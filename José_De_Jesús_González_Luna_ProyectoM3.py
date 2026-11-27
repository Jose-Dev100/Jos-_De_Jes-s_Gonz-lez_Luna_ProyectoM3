# Proyecto M3: Simulación de una Máquina de Galton
# Se simulan 3,000 canicas y se grafica en qué contenedor cae cada una.

# Módulo para generar decisiones aleatorias
import random
# Módulo para crear el histograma
import matplotlib.pyplot as plt


def simular_canica(niveles=12):
    """Simula el recorrido de una sola canica por los niveles de obstáculos.

    En cada nivel la canica elige al azar ir a la izquierda o a la derecha.
    Cada movimiento a la derecha la desplaza un contenedor hacia la derecha;
    cada movimiento a la izquierda la deja en la misma posición.

    Args:
        niveles (int, opcional): Número de niveles de obstáculos.
            Por defecto es 12.

    Returns:
        int: Número del contenedor final donde cae la canica,
        entre 0 (todo izquierda) y `niveles` (todo derecha).
    """
    # La canica empieza en el contenedor 0
    contenedor = 0

    # Se repite una decisión por cada nivel de obstáculos
    for _ in range(niveles):
        # 0 = izquierda, 1 = derecha
        if random.randint(0, 1) == 1:
            # Ir a la derecha suma un contenedor
            contenedor += 1

    # Se regresa el contenedor final
    return contenedor


def graficar_resultados(datos, niveles=12):
    """Genera un histograma con el contenedor final de cada canica.

    Args:
        datos (list[int]): Lista con los contenedores finales de las canicas.
        niveles (int, opcional): Número de niveles usados en la simulación.
            Por defecto es 12.

    Returns:
        None: Solo muestra el gráfico en pantalla.
    """
    # Un borde por contenedor, centrado en cada número entero
    bordes = [i - 0.5 for i in range(niveles + 2)]

    # Se dibujan las barras del histograma
    plt.hist(datos, bins=bordes, edgecolor="black")

    # Título y nombres de los ejes
    plt.title("Máquina de Galton: 3,000 canicas")
    plt.xlabel("Distribución de canicas")
    plt.ylabel("Cantidad de canicas")

    # Se muestra un número por cada contenedor
    plt.xticks(range(niveles + 1))

    # Se muestra el gráfico
    plt.show()


def main():
    """Simula 3,000 canicas y muestra el histograma de resultados."""
    # Lista donde se guarda el contenedor final de cada canica
    resultados = []

    # Se simulan las 3,000 canicas
    for _ in range(3000):
        resultados.append(simular_canica())

    # Se grafican los resultados
    graficar_resultados(resultados)


# Solo se ejecuta si el archivo se corre directamente
if __name__ == "__main__":
    main()
