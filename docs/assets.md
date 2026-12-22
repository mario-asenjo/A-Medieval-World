# Catálogo de assets

Cada pieza del juego tiene una fila con su nombre de archivo, medidas, fotogramas, direcciones, fase y prioridad:

- [`data/catalogo_graficos.csv`](../data/catalogo_graficos.csv)
- [`data/catalogo_audio.csv`](../data/catalogo_audio.csv)

GitHub los muestra como tabla y permite buscar en ellos. También se abren con Excel o LibreOffice.

## Cuánto hay

| Categoría | Fase 1 | Fase 2 | Fase 3 | Piezas | Imágenes |
|---|---|---|---|---|---|
| Terreno | 20 | 5 | 14 | 39 | 212 |
| Vegetación y cultivos | 32 | 36 | 56 | 124 | 344 |
| Rocas y vetas | 3 | 2 | 3 | 8 | 24 |
| Edificios, obras y murallas | 55 | 30 | 9 | 94 | 144 |
| Capitales | 10 | 20 | 30 | 60 | 72 |
| Ruinas | 4 | 0 | 21 | 25 | 64 |
| Interiores y muebles | 19 | 10 | 1 | 30 | 193 |
| Atrezo del mundo | 15 | 4 | 1 | 20 | 44 |
| Personaje jugador | 62 | 162 | 34 | 258 | 5.886 |
| NPCs | 67 | 95 | 47 | 209 | 5.300 |
| Retratos | 14 | 10 | 6 | 30 | 90 |
| Fauna | 24 | 0 | 8 | 32 | 536 |
| Enemigos | 0 | 18 | 6 | 24 | 357 |
| Vehículos y asedio | 2 | 3 | 1 | 6 | 131 |
| Iconos | 131 | 77 | 45 | 253 | 253 |
| Interfaz | 41 | 4 | 3 | 48 | 202 |
| Estandartes | 9 | 8 | 3 | 20 | 20 |
| Efectos | 15 | 9 | 2 | 26 | 152 |
| **Total** | 523 | 493 | 290 | **1.306** | 14.024 |

Una pieza es un archivo. Las imágenes cuentan cada fotograma, dirección y variante que hay dentro.

### Sonido

| Categoría | Fase 1 | Fase 2 | Fase 3 | Piezas | Tomas |
|---|---|---|---|---|---|
| Música | 6 | 5 | 4 | 15 | 15 |
| Ambiente | 9 | 2 | 3 | 14 | 14 |
| Pasos | 6 | 0 | 1 | 7 | 42 |
| Efectos | 29 | 22 | 2 | 53 | 137 |
| Animales | 6 | 4 | 1 | 11 | 35 |
| Voces | 5 | 1 | 0 | 6 | 36 |
| Interfaz | 18 | 0 | 0 | 18 | 22 |
| **Total** | 79 | 34 | 11 | **124** | 301 |

### Por entrega

| Entrega | Contenido | Piezas gráficas | Imágenes | Sonidos |
|---|---|---|---|---|
| 0 | Prototipo: roble, hacha, pradera y personaje base | 26 | 264 | 10 |
| 1A | Un reino: Valdorna jugable | 278 | 2.183 | 49 |
| 1B | Asentamiento, puestos y contratación | 164 | 1.376 | 13 |
| 1C | Mundo vivo: aspirantes y caravanas | 55 | 494 | 7 |
| 2A | Combate personal | 287 | 4.488 | 21 |
| 2B | Ejércitos e invasiones | 72 | 930 | 5 |
| 2C | Coronación, Peñahierro y Sombraverde con arte propio | 134 | 1.570 | 8 |
| 3 | Tres reinos restantes, Corona Hundida y pulido | 290 | 2.719 | 11 |

**El primer reino jugable** son las entregas 0 y 1A: 304 piezas gráficas. Es lo único que se dibuja o se busca ahora.

## Columnas

| Columna | Significado |
|---|---|
| id | Nombre único de la pieza. No cambia aunque se rehaga el dibujo |
| archivo | Ruta final dentro del repositorio |
| ancho, alto | Píxeles de **un** fotograma |
| fotogramas, direcciones, variantes | Cuántos hay dentro del archivo |
| imagenes | Fotogramas × direcciones × variantes |
| reino | Reino al que pertenece, o «comun» |
| fase, entrega | Cuándo hace falta |
| prioridad | A: sin ella no funciona. B: necesaria para que se vea bien. C: pulido |
| roles | Roles que la usan |

## Reglas para crear las piezas

- PNG con transparencia, sin suavizado y con la paleta maestra de 48 colores.
- En una hoja, los fotogramas van en columnas y las direcciones en filas. Si hay variantes, cada una añade su bloque de filas debajo.
- El personaje dibuja 5 direcciones en este orden: norte, noreste, este, sureste y sur. Las otras 3 se obtienen con espejo.
- La fauna y los animales enemigos dibujan 3 (noreste, este y sureste) y reflejan las otras 3.
- Personaje: lienzo de 32 × 48 en reposo, andar, leer y hablar; de 96 × 96 al atacar y a caballo; de 64 × 64 en el resto. Los pies van siempre en el centro inferior, a 4 px del borde, para que el hacha en alto no se corte.
- Ropa, armaduras, armas y NPCs son capas sobre el cuerpo base y comparten su plantilla exacta.
- Pelo, barba y casco son una imagen por dirección. El juego la coloca en cada fotograma, y así no hay que redibujarlos en cada animación.
- La luz llega siempre desde arriba a la izquierda.
- La interfaz se dibuja para 960 × 540 y se amplía por números enteros.
- Las estaciones se hacen con cambio de paleta y la capa de nieve; no tienen piezas propias.

## Animaciones del personaje

| Animación | Fotogramas | Lienzo | Milisegundos por fotograma | Fase |
|---|---|---|---|---|
| Reposo | 4 | 32 × 48 | 220 | 1 |
| Andar y correr | 8 | 32 × 48 | 90 | 1 |
| Talar | 6 | 64 × 64 | 100 | 1 |
| Picar | 6 | 64 × 64 | 100 | 1 |
| Recoger | 4 | 64 × 64 | 110 | 1 |
| Abrir menú o leer | 2 | 32 × 48 | 300 | 1 |
| Trabajar en un puesto | 4 | 64 × 64 | 140 | 1 |
| Sembrar y segar | 6 | 64 × 64 | 110 | 1 |
| Forjar | 6 | 64 × 64 | 110 | 1 |
| Hablar y regatear | 4 | 32 × 48 | 180 | 1 |
| Colocar trampa u obra | 4 | 64 × 64 | 120 | 1 |
| Tocar el cuerno | 3 | 64 × 64 | 200 | 1 |
| Señalar o mandar | 2 | 64 × 64 | 250 | 1 |
| Atacar | 6 | 96 × 96 | 80 | 2 |
| Disparar | 5 | 64 × 64 | 100 | 2 |
| Bloquear | 2 | 64 × 64 | 120 | 2 |
| Pescar | 4 | 64 × 64 | 250 | 2 |
| Esquivar | 5 | 64 × 64 | 60 | 2 |
| Recibir daño | 2 | 64 × 64 | 100 | 2 |
| Caer | 6 | 64 × 64 | 120 | 2 |
| Gritar | 3 | 64 × 64 | 140 | 2 |
| Cabalgar | 6 | 96 × 96 | 90 | 2 |
| Carga a caballo | 4 | 96 × 96 | 80 | 2 |
| Bendecir y rezar | 4 | 64 × 64 | 200 | 2 |
| Curar | 4 | 64 × 64 | 180 | 2 |
| Eco de las ruinas | 6 | 64 × 64 | 140 | 3 |

## Pendiente

- 56 iconos del árbol de estadísticas esperan a que se diseñen sus ventajas. Solo la rama de Tala está definida.
- El logotipo espera al nombre definitivo.
- El origen y la licencia de cada recurso se anotarán por id al buscarlo o crearlo.
