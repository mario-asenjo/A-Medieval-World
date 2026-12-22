# Assets públicos para el primer reino

22 de diciembre de 2026 · Cubre las fases 0 y 1A (Valdorna)

No he encontrado ningún paquete de píxel ya dibujado que encaje con vuestras medidas y se pueda subir a un repositorio público. Sí hay modelos 3D gratuitos, con licencia CC0, que se convierten a píxel con la cámara exacta del juego. Es la técnica que el GDD ya recomendaba, y con ella buena parte del trabajo pasa de dibujar a convertir y retocar.

De 65 grupos de piezas, **12 sirven tal cual, 37 sirven con retoques y 16 hay que crearlos**.

## La prueba

![Escena de prueba con piezas convertidas](img/prueba-encaje.png)

Terreno, edificios, árboles y personajes son de KayKit, convertidos sin retocar y reducidos a 48 colores. Es una prueba de encaje, no el arte final.

- **El hexágono coincide.** Con la cámara a 40,5° sale de 64 × 48 px, con filas cada 36 px, como pide el GDD.
- **El personaje funciona.** Andar y dar un hachazo salen en 5 direcciones. El hachazo se corta por arriba en un lienzo de 64 × 64: hay que bajar el personaje dentro del lienzo o reducirlo un poco.
- **Falta carácter.** El verde es chillón, se nota la línea entre hexágonos y el castillo es de cuento. La parte severa y monumental del GDD hay que ponerla con paleta, escala y piezas propias.

## Recomendación

1. Usar **KayKit como base única** de terreno, edificios y personajes, para que todo parezca del mismo juego.
2. Completar con Quaternius lo que falte (animales, cultivos, ropa), ajustando proporciones.
3. Crear a mano lo que da identidad: acueducto y granero de Valdorna, ruinas, vetas, transiciones, libro de mercado y rueda de órdenes.

## Pieza a pieza

### Terreno

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Pradera, 3 variantes | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir; suavizar la línea entre hexágonos y crear 2 variantes: solo trae una |
| Agua, ríos y costa | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir 12 formas de río, 2 cruces y 5 costas; la animación del agua hay que crearla |
| Caminos | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir 13 formas; falta la versión empedrada |
| Laderas y acantilados de 16 px | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Reducir la altura al 66 % para que un nivel mida 16 px; pintar cara de roca |
| Suelo de bosque, roca, arena y marisma | Hay que crearla | Ninguna | Partir de la pieza de pradera y cambiar textura |
| Transiciones entre superficies | Hay que crearla | Ninguna | No hay ninguna con esta medida |

### Vegetación

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Árboles, tocón y tamaños | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon)<br>[KayKit Forest Nature Pack (gratis)](https://kaylousberg.itch.io/kaykit-forest) | Dos especies con tocón en el primero; la tercera y los brotes, del segundo |
| Arbustos y hierba | Sirve con retoques | [KayKit Forest Nature Pack (gratis)](https://kaylousberg.itch.io/kaykit-forest) | Convertir |
| Flores y plantas silvestres | Sirve con retoques | [Stylized Nature MegaKit (parte gratis)](https://quaternius.com/packs/stylizednaturemegakit.html) | Convertir; confirmar qué incluye la parte gratis |
| Trigo y cultivos en 4 estados | Sirve con retoques | [Ultimate Crops Pack](https://quaternius.com/packs/ultimatecrops.html)<br>[KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | El primero trae 5 fases por cultivo; el campo maduro está en el segundo |
| Bayas y setas recolectables | Hay que crearla | Ninguna | Ninguna página consultada las confirma |

### Recursos

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Roca y piedra | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir 5 rocas; falta el estado agotado |
| Vetas de hierro y carbón, llena y agotada | Hay que crearla | Ninguna | Añadir mineral a las rocas ya convertidas |

### Edificios

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Leñera, mina, herrería, mercado y taberna | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir; vienen en 4 colores. Un solo nivel de los 3 previstos |
| Casas (2) y pozo | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir a 72-96 px de alto |
| Huerto, molino y molino de agua | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir |
| Carbonera, horno de pan y tienda | Hay que crearla | Ninguna | Combinar piezas de los edificios ya convertidos |
| Hoguera | Hay que crearla | Ninguna | El fuego se toma de reactorcore-fx |
| Empalizada, vallas y tienda de campaña | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir |
| Solar, andamio y tres fases de obra | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir |

### Capital

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Castillo, murallas, puertas, torres e iglesia | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir. El castillo es de cuento: agrandar y simplificar para la escala severa del GDD |
| Acueducto y granero colosales de Valdorna | Hay que crearla | Ninguna | Son la silueta propia del reino; no hay equivalente |

### Ruinas

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Cinco piezas | Hay que crearla | Ninguna | Solo hay un edificio destruido en kaykit-hex |

### Interiores

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Casa, taberna, tienda y taller | Sirve con retoques | [KayKit Furniture Bits 1.0](https://github.com/KayKit-Game-Assets/KayKit-Furniture-Bits-1.0)<br>[KayKit Restaurant Bits 1.0](https://github.com/KayKit-Game-Assets/KayKit-Restaurant-Bits-1.0)<br>[Fantasy Props MegaKit (parte gratis)](https://quaternius.com/packs/fantasypropsmegakit.html)<br>[Medieval Village MegaKit (parte gratis)](https://quaternius.com/packs/medievalvillagemegakit.html) | Muebles y paredes; descartar los objetos modernos |

### Personaje

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Cuerpo del jugador en 5 direcciones | Sirve con retoques | [KayKit Adventurers 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-adventurers) | Convertir; cambiar la ropa de aventurero |
| Ropa de campesino | Sirve con retoques | [Modular Character Outfits - Fantasy (gratis: Peasant y Ranger)](https://quaternius.itch.io/modular-character-outfits-fantasy) | Otro esqueleto y otras proporciones: elegir una sola familia para todos los personajes |
| Reposo, andar y recoger | Sirve con retoques | [KayKit Adventurers 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-adventurers) | Ya incluidas; andar y reposo probados |
| Talar, picar, cavar, martillear, serrar y pescar | Sirve con retoques | [KayKit Character Animations 1.1 (gratis)](https://kaylousberg.itch.io/kaykit-character-animations) | Convertir; comprobar que encaja con el esqueleto del personaje |
| Leer el libro o abrir menú | Hay que crearla | Ninguna | Adaptar una animación de uso de objeto |
| Hacha, pico, martillo y farol | Sirve con retoques | [KayKit RPG Tools Bits (gratis)](https://kaylousberg.itch.io/rpg-tools-bits)<br>[KayKit Adventurers 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-adventurers) | Convertir como capa aparte |

### NPCs

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| 12 bases combinables | Sirve con retoques | [KayKit Adventurers 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-adventurers)<br>[Modular Character Outfits - Fantasy (gratis: Peasant y Ranger)](https://quaternius.itch.io/modular-character-outfits-fantasy)<br>[Universal Base Characters (parte gratis)](https://quaternius.com/packs/universalbasecharacters.html) | Cinco cuerpos en el primero; el resto, combinando ropa, pelo y color |
| Niños y ancianos | Hay que crearla | Ninguna | Ajustar proporciones y pelo sobre las bases |

### Retratos

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Mercader, posadero, aldeano, anciano, niño y guardia | Sirve con retoques | [RPG NPC Portrait Pack (12 retratos)](https://opengameart.org/content/rpg-npc-portrait-pack) | Pasar a la paleta del juego; provisional. Alternativa: retratos sacados de los modelos |

### Fauna

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Vaca, oveja, cerdo y caballo | Sirve con retoques | [LowPoly Animated Farm Animals](https://opengameart.org/content/lowpoly-animated-farm-animal-pack) | Convertir |
| Gallina | Sirve con retoques | [Farm Animals Set](https://vertexcat.itch.io/farm-animals-set) | Convertir; comprobar la animación |
| Conejo | Sirve con retoques | [Rabbit](https://opengameart.org/content/rabbit-0) | Convertir; igualar el estilo, es más realista |
| Ciervo | Sirve con retoques | [Ultimate Animated Animal Pack](https://quaternius.com/packs/ultimateanimatedanimals.html) | La página habla de 12 animales sin nombrarlos: confirmar al descargar |
| Pájaros | Hay que crearla | Ninguna | Pocos píxeles: más rápido dibujarlos |

### Transporte

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Carretilla | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir |

### Objetos

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Barriles, cajas, sacos, cubos, tablones y piedra | Sirve con retoques | [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Convertir |

### Iconos

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Materiales, comida y objetos básicos | Sirve | [Idylwild's Inventory (50 iconos de 32×32)](https://opengameart.org/content/idylwilds-inventory) | Ya son píxel a 32×32 |
| Herramientas | Sirve | [CC0 Tool Icons (32×32)](https://opengameart.org/content/cc0-tool-icons) | 32×32; varios autores, revisar coherencia |
| Lingotes, minerales, textiles y monedas | Sirve con retoques | [KayKit Resource Bits (gratis)](https://kaylousberg.itch.io/resource-bits) | Convertir a 32×32 |
| Comida que falte | Sirve con retoques | [Ultimate Food Pack](https://quaternius.com/packs/ultimatefood.html) | Convertir a 32×32 |
| Símbolos de rol, estado y mapa | Sirve con retoques | [Game-icons.net (SVG de un color)](https://github.com/game-icons/icons) | Reducir y retocar: son vectores de un color |

### Interfaz

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Marcos y paneles | Sirve con retoques | [Fantasy UI Borders (más de 130)](https://kenney-assets.itch.io/fantasy-ui-borders) | Colorear en madera y pergamino |
| Botones, barras y casillas | Sirve con retoques | [Pixel UI Pack (750 piezas)](https://www.kenney.nl/assets/pixel-ui-pack) | Pasar a la paleta del juego |
| Cursores | Sirve | [Cursor Pixel Pack (180, 16×16)](https://kenney.nl/assets/cursor-pixel-pack) | 16×16, ampliar por números enteros |
| Tipografía de texto y títulos | Sirve | [Jersey 10](https://github.com/google/fonts/tree/main/ofl/jersey10)<br>[Pixelify Sans](https://github.com/google/fonts/tree/main/ofl/pixelifysans) | Tienen tildes, ñ, ¿, ¡, comillas y euro |
| Rueda de órdenes, libro de mercado y mapa | Hay que crearla | Ninguna | Son propios de este juego |

### Efectos

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Fuego y humo | Sirve | [Fire Smoke Animations (píxel)](https://opengameart.org/content/fire-smoke-animations) | Ya son píxel y animados |
| Astillas, chispas, polvo, lluvia, nieve y niebla | Hay que crearla | Ninguna | Mejor con partículas de Godot |

### Estandartes

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Seis formas de escudo | Hay que crearla | Ninguna | Símbolos disponibles en game-icons |

### Música

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Viaje por Valdorna | Sirve | [Medieval: Exploration](https://opengameart.org/content/medieval-exploration) | Comprobar el bucle al oírla |
| Aldea y taberna | Sirve | [Medieval: The Old Tower Inn (con bucle)](https://opengameart.org/content/medieval-the-old-tower-inn) | Trae versión en bucle |
| Noche | Hay que crearla | Ninguna | Buscar o encargar: Fable no hace música |

### Sonido

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Pasos por superficie | Sirve | [Footsteps on different surfaces](https://opengameart.org/content/footsteps-on-different-surfaces)<br>[RPG Audio](https://www.kenney.nl/assets/rpg-audio) | Hierba, grava, madera, agua y piedra |
| Talar y caída del árbol | Sirve | [Wood Chopping Sound Pack (100 WAV)](https://yuralria.itch.io/wood-gathering-sound-pack) | Descartar las motosierras |
| Picar piedra | Sirve con retoques | [Pickaxe mining stone](https://freesound.org/people/ryanconway/sounds/240801/) | Un solo golpe: hacer variaciones de tono |
| Yunque | Sirve con retoques | [Anvil 1](https://bigsoundbank.com/anvil-1-s3589.html) | Cortar golpes sueltos |
| Interfaz y monedas | Sirve | [Interface Sounds (100)](https://opengameart.org/content/interface-sounds)<br>[RPG Audio](https://www.kenney.nl/assets/rpg-audio) | Nada |
| Oveja y gallinas | Sirve | [Sheep 1](https://bigsoundbank.com/sheep-1-s2343.html)<br>[Hens Lays](https://bigsoundbank.com/hens-lays-s0978.html) | BigSoundBank también lista vaca, caballo y gallo |
| Ambiente de campo y río | Sirve | [Park ambiences: pájaros, río y viento](https://opengameart.org/content/park-ambiences) | Nada |
| Ambiente de mercado | Sirve con retoques | [Outdoor Market 1](https://bigsoundbank.com/outdoor-market-1-s2728.html) | Grabado en Francia hoy: revisar que no se oigan coches ni frases claras |

### Textos

| Pieza | Estado | Fuente | Qué hay que hacer |
| --- | --- | --- | --- |
| Diálogos, rumores y misiones | Hay que crearla | Ninguna | Se escriben en el proyecto; Fable no los dibuja |

## Datos para convertir los modelos

| Parámetro | Valor |
| --- | --- |
| Cámara | Ortográfica, elevación 40,5° (seno = 0,6495), mirando desde el sur |
| Escala | 32 px por unidad de Blender |
| Hexágono de KayKit | 2 unidades de ancho, 1 de alto; escala vertical 0,66 para un nivel de 16 px |
| Casas | Escala 2,2 a 2,4 |
| Personaje | Escala 0,55, girando 45° entre direcciones |
| Bordes | Transparencia sin grados intermedios y paleta única para todas las piezas |

## Fuentes y licencias

El repositorio es público, así que subir un archivo es redistribuirlo. **CC0** se puede subir sin condiciones. **CC BY** se puede subir citando al autor. **OFL** (tipografías) exige incluir su texto de licencia.

«Solo la página» significa que se ha leído la licencia y la descripción, pero no se han abierto los archivos. Los sonidos y la música no se han escuchado. En las páginas consultadas mediante copia guardada, conviene mirar la licencia otra vez al descargar.

| Paquete | Autor | Licencia | ¿Al repositorio? | Comprobado |
| --- | --- | --- | --- | --- |
| [KayKit Medieval Hexagon Pack 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-medieval-hexagon) | Kay Lousberg (KayKit) | CC0 1.0 | sí | archivos abiertos y convertidos a píxel |
| [KayKit Adventurers 1.0 (gratis)](https://kaylousberg.itch.io/kaykit-adventurers) | Kay Lousberg (KayKit) | CC0 1.0 | sí | archivos abiertos y convertidos a píxel |
| [KayKit Character Animations 1.1 (gratis)](https://kaylousberg.itch.io/kaykit-character-animations) | Kay Lousberg (KayKit) | CC0 1.0 | sí | solo la página |
| [KayKit RPG Tools Bits (gratis)](https://kaylousberg.itch.io/rpg-tools-bits) | Kay Lousberg (KayKit) | CC0 1.0 | sí | solo la página |
| [KayKit Resource Bits (gratis)](https://kaylousberg.itch.io/resource-bits) | Kay Lousberg (KayKit) | CC0 1.0 | sí | solo la página |
| [KayKit Forest Nature Pack (gratis)](https://kaylousberg.itch.io/kaykit-forest) | Kay Lousberg (KayKit) | CC0 1.0 | sí | solo la página |
| [KayKit Furniture Bits 1.0](https://github.com/KayKit-Game-Assets/KayKit-Furniture-Bits-1.0) | Kay Lousberg (KayKit) | CC0 1.0 | sí | lista de archivos |
| [KayKit Restaurant Bits 1.0](https://github.com/KayKit-Game-Assets/KayKit-Restaurant-Bits-1.0) | Kay Lousberg (KayKit) | CC0 1.0 | sí | lista de archivos |
| [Modular Character Outfits - Fantasy (gratis: Peasant y Ranger)](https://quaternius.itch.io/modular-character-outfits-fantasy) | Quaternius | CC0 1.0 | sí | solo la página |
| [Universal Base Characters (parte gratis)](https://quaternius.com/packs/universalbasecharacters.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [Ultimate Crops Pack](https://quaternius.com/packs/ultimatecrops.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [Ultimate Food Pack](https://quaternius.com/packs/ultimatefood.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [Ultimate Animated Animal Pack](https://quaternius.com/packs/ultimateanimatedanimals.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [LowPoly Animated Farm Animals](https://opengameart.org/content/lowpoly-animated-farm-animal-pack) | Quaternius | CC0 1.0 | sí | solo la página |
| [Stylized Nature MegaKit (parte gratis)](https://quaternius.com/packs/stylizednaturemegakit.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [Fantasy Props MegaKit (parte gratis)](https://quaternius.com/packs/fantasypropsmegakit.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [Medieval Village MegaKit (parte gratis)](https://quaternius.com/packs/medievalvillagemegakit.html) | Quaternius | CC0 1.0 | sí | solo la página |
| [Farm Animals Set](https://vertexcat.itch.io/farm-animals-set) | VertexCat | CC0 1.0 | sí | solo la página |
| [Rabbit](https://opengameart.org/content/rabbit-0) | CDmir y TinyWorlds | CC0 1.0 | sí | solo la página |
| [Idylwild's Inventory (50 iconos de 32×32)](https://opengameart.org/content/idylwilds-inventory) | Idylwild | CC0 1.0 | sí | solo la página |
| [CC0 Tool Icons (32×32)](https://opengameart.org/content/cc0-tool-icons) | AntumDeluge y otros | CC0 1.0 | sí | solo la página |
| [Game-icons.net (SVG de un color)](https://github.com/game-icons/icons) | Lorc, Delapouite y otros | CC BY 3.0 (algunos CC0) | sí, citando a cada autor | archivos abiertos |
| [Pixel UI Pack (750 piezas)](https://www.kenney.nl/assets/pixel-ui-pack) | Kenney | CC0 1.0 | sí | solo la página |
| [Fantasy UI Borders (más de 130)](https://kenney-assets.itch.io/fantasy-ui-borders) | Kenney | CC0 1.0 | sí | solo la página |
| [Cursor Pixel Pack (180, 16×16)](https://kenney.nl/assets/cursor-pixel-pack) | Kenney | CC0 1.0 | sí | solo la página |
| [Pixelify Sans](https://github.com/google/fonts/tree/main/ofl/pixelifysans) | The Pixelify Sans Project Authors | SIL OFL | sí, con su OFL.txt | tildes, ñ, ¿ y ¡ comprobadas en el archivo |
| [Jersey 10](https://github.com/google/fonts/tree/main/ofl/jersey10) | The Soft Type Project Authors | SIL OFL | sí, con su OFL.txt | tildes, ñ, ¿ y ¡ comprobadas en el archivo |
| [Fire Smoke Animations (píxel)](https://opengameart.org/content/fire-smoke-animations) | Reactorcore | CC0 1.0 | sí | solo la página |
| [RPG NPC Portrait Pack (12 retratos)](https://opengameart.org/content/rpg-npc-portrait-pack) | IDoTheDrawing | CC BY 3.0 | sí, citando al autor | solo la página |
| [Medieval: Exploration](https://opengameart.org/content/medieval-exploration) | RandomMind | CC0 1.0 | sí | solo la página |
| [Medieval: The Old Tower Inn (con bucle)](https://opengameart.org/content/medieval-the-old-tower-inn) | RandomMind | CC0 1.0 | sí | solo la página |
| [RPG Audio](https://www.kenney.nl/assets/rpg-audio) | Kenney | CC0 1.0 | sí | solo la página |
| [Interface Sounds (100)](https://opengameart.org/content/interface-sounds) | Kenney | CC0 1.0 | sí | solo la página |
| [Footsteps on different surfaces](https://opengameart.org/content/footsteps-on-different-surfaces) | congusbongus | CC BY 3.0 | sí, citando al autor | solo la página |
| [Wood Chopping Sound Pack (100 WAV)](https://yuralria.itch.io/wood-gathering-sound-pack) | Yuralria | Propia: uso libre; prohíbe revenderlo sin cambios | sí, según su página | solo la página |
| [Pickaxe mining stone](https://freesound.org/people/ryanconway/sounds/240801/) | ryanconway | CC BY 4.0 | sí, citando al autor | solo la página |
| [Anvil 1](https://bigsoundbank.com/anvil-1-s3589.html) | Pablo Bergel (BigSoundBank) | CC0 | sí | solo la página |
| [Sheep 1](https://bigsoundbank.com/sheep-1-s2343.html) | Joseph Sardin (BigSoundBank) | CC0 | sí | solo la página |
| [Hens Lays](https://bigsoundbank.com/hens-lays-s0978.html) | Joseph Sardin (BigSoundBank) | CC0 | sí | solo la página |
| [Outdoor Market 1](https://bigsoundbank.com/outdoor-market-1-s2728.html) | BigSoundBank | CC0 | sí | solo la página |
| [Park ambiences: pájaros, río y viento](https://opengameart.org/content/park-ambiences) | Thimras | CC0 1.0 | sí | solo la página |

## Descartados

| Paquete | Motivo |
| --- | --- |
| [Pixel Hex 2](https://zeshio.itch.io/pixel-hex-2) | Hexágono con lado plano arriba; la licencia comercial cuesta 60 $ y no permite redistribuir |
| [Hexagon Realms](https://widseylabs.itch.io/hexagon-realms) | Muy completo, pero de 30 × 34 px y sin permiso para redistribuir |
| [Hex Terrain Series](https://atlaschief.itch.io/hex-terrain-series) | Vértice arriba, pero en 64 × 64 px y sin permiso para redistribuir |
| [Medieval Strategy Tileset](https://opengameart.org/content/medieval-strategy-tileset-size-16x16-hexagonal) | Hexágonos de 16 × 16 px, demasiado pequeños |
| [Generador LPC](https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator) | Otra perspectiva; muchas piezas son CC BY-SA o GPL, que obligan a compartir los derivados igual |
| [Medieval Villagers](https://awlencompasing.itch.io/isometric-pre-rendered-medieval-villagers) | 8 direcciones y armadura por capas, pero de pago, con animaciones solo de andar y combate, y licencia sin confirmar |
| [Free Pixel Art Characters](https://benchmoth.itch.io/free-pixel-art-characters-cc0) | CC0 y 8 direcciones, pero solo reposo y andar. Útil como provisional en la fase 0 |
| [Ambientes de Thowsen](https://thowsenmedia.itch.io/video-game-natural-ambience-sounds) | Trae mercado medieval, pero prohíbe redistribuir |

Los mismos datos están en `data/assets_publicos.csv` (piezas) y `data/assets_publicos_fuentes.csv` (paquetes).
