# Proyecto M3: Simulación de una Máquina de Galton

Proyecto final del curso **Fundamentos de Python**. El programa simula una Máquina de Galton con 3,000 canicas y muestra el resultado en un histograma.

## ¿Qué es la Máquina de Galton?

Es un tablero con filas de obstáculos (clavos). Una canica cae desde arriba y, en cada fila, rebota hacia la **izquierda** o hacia la **derecha** con la misma probabilidad. Al final cae en uno de varios contenedores.

Como llegar a los contenedores del centro puede ocurrir por muchas combinaciones de rebotes, y llegar a los extremos solo por muy pocas, la mayoría de las canicas termina cerca del centro. Al repetir el experimento muchas veces, el histograma toma la forma de una **campana** (distribución normal).

## Lógica del programa

1. `simular_canica(niveles=12)`: simula una sola canica. En cada uno de los 12 niveles decide al azar (`random.randint(0, 1)`) si va a la izquierda (0) o a la derecha (1). Cada derecha suma un contenedor. Regresa un entero entre 0 y 12.
2. `main()`: llama a `simular_canica` 3,000 veces y guarda cada resultado en una lista.
3. `graficar_resultados(datos)`: recibe la lista y dibuja el histograma con `matplotlib`.

No se usa la función `normal()`: la forma de campana aparece sola gracias a los pasos aleatorios.

## Histograma

El gráfico incluye:

- **Título:** Máquina de Galton: 3,000 canicas
- **Eje X:** Distribución de canicas
- **Eje Y:** Cantidad de canicas

## Cómo ejecutarlo

1. Instala Python 3 y matplotlib:

   ```bash
   pip install matplotlib
   ```

2. Ejecuta el script:

   ```bash
   python José_De_Jesús_González_Luna_ProyectoM3.py
   ```

## Estructura del repositorio

```
.
├── José_De_Jesús_González_Luna_ProyectoM3.py
└── README.md
```

## Reflexión sobre funciones y módulos

Dividir el programa en funciones hizo el código más ordenado y fácil de probar. Cada función hace una sola tarea: una simula una canica y otra grafica. Gracias a eso pude reutilizar `simular_canica` 3,000 veces sin repetir código, y los parámetros opcionales (como `niveles=12`) permiten cambiar la simulación sin modificar la función.

Los módulos me ahorraron mucho trabajo. Con `random` obtuve las decisiones aleatorias y con `matplotlib` creé el histograma sin dibujarlo desde cero. Aprendí que importar módulos permite aprovechar código ya hecho y concentrarme en la lógica de mi proyecto.

## Autor

José de Jesús González Luna
