# Generador de gráficos

Los gráficos propios del juego se dibujan con código: cada pieza es un modelo de vóxeles (1 vóxel = 1 px de ancho) que se proyecta con la cámara del juego (ortográfica, 40,5°, hexágono de 64 × 48 px) y se pinta solo con los colores de `paleta.py`.

- `paleta.py`: paleta maestra, por rampas de oscuro a claro.
- `motor.py`: proyección, luz, sombras y contorno.
- `texturas.py`: sillares, teja, tablas.
- `terreno.py`: celdas hexagonales con faldón de 16 px; la textura se repite cada 4 × 8 celdas para que no se vea la junta.
- `edificios.py`, `arboles.py`, `personaje.py`: modelos. El personaje es articulado: una pose y un rumbo dan cualquier fotograma en 8 direcciones.
- `escena.py`, `muestra.py`: escena y láminas de la muestra de estilo.

Uso: `pip install numpy scipy pillow` y `python3 muestra.py <carpeta de salida>`.
