# Advent of Code en Culebra

Hay una solución por día del [calendario 2025](https://adventofcode.com/2025)
y del [calendario 2026](https://adventofcode.com/2026). Cada programa imprime
una respuesta por línea, en orden. El día 12 de cada año tiene una sola parte
de programación.

## Ejecutar

Desde la raíz del repositorio, guardá tu entrada en la carpeta del día como
`input.txt`, sin quitar espacios. Para el día 6 de 2025, por ejemplo, usá
`aoc/2025/6/input.txt` y ejecutá lo siguiente.

```sh
python3 -m culebra.interpreter aoc/2025/6/sol.culebra
```

Las entradas personales de estos dos años están excluidas de Git.
Los programas leen archivos locales y no envían respuestas.

## Comprobar los ejemplos

```sh
python3 aoc/check.py
```

El verificador usa un directorio temporal por caso. Ejecuta cada
`sol.culebra` con el intérprete del repositorio y compara la salida con
`expected.txt`. Los casos combinan ejemplos públicos y datos sintéticos.
Algunos resultados de segunda parte se calcularon localmente.

* En 2025/8 se toman 10 pares para la muestra de 20 puntos y 1000 para la entrada completa.
* En 2026/6 la muestra solo contiene nueve luces. El verificador genera otra grilla para probar las coordenadas de la luz 2026.
* En 2026/7 se agregaron relaciones a la muestra para incluir una incógnita X.
* En 2026/12 se resumen los recorridos por lado. Esto supone que las puertas útiles de salas vecinas se alinean, como en el diseño del ejercicio.

## Algoritmos

| Día | 2025 | 2026 |
| --- | --- | --- |
| 1 | Vueltas y cruces del cero | Frecuencias de identificadores |
| 2 | Generación de bloques repetidos | Recorrido circular y agrupación por color |
| 3 | Selección voraz de dígitos | Rotación de un lado del cuadrado |
| 4 | Cola de rollos accesibles | Períodos compatibles con comodines |
| 5 | Unión de intervalos ordenados | Búsqueda en anchura de valores alcanzables |
| 6 | Lectura por filas y columnas | Distancias a dos esquinas y orientación |
| 7 | Conteo de caminos por columna | Eliminación gaussiana dispersa con enteros |
| 8 | Componentes disjuntas | Búsqueda binaria e inversión de índices |
| 9 | Barrido y sumas acumuladas en coordenadas comprimidas | Propagación de restricciones y búsqueda de un ciclo único |
| 10 | Subconjuntos por paridad y memoización | Asignación de refugios y búsqueda A* |
| 11 | Caminos en un grafo dirigido acíclico | Preimagen de intervalos |
| 12 | Rotaciones, reflexiones y búsqueda con memoización | Distancias entre lados por nivel de expansión |
