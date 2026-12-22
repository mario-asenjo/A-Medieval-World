# Mini-GDD v0.1: RPG medieval de gestión

Versión 0.1 · 22 de diciembre de 2026

El juego se sostiene sobre una idea: lo que hoy haces con tus manos, mañana lo encargas y pasado lo gobiernas. Este documento completa los huecos del v0.0.1 y resuelve las contradicciones que tenía.

## Decisiones de esta versión

| Tema | En el v0.0.1 | En el v0.1 |
| --- | --- | --- |
| Mapa | «Celdas hexagonales…» | Mundo continuo de unas 1.260 comarcas, seis reinos en anillo y un centro en ruinas |
| Roles | Vacío | 12 roles en cuatro grupos, separados del rango social |
| Rangos | Mezclados con los roles | Cinco: campesino, vecino, maestre, señor y rey |
| Motor | Pendiente de las referencias | Godot 4.8 con C#, con la simulación separada del motor |
| Controles | Pendiente | Un gesto: tocar para hacer, mantener para encargar |
| Mercado | Precios fijos durante 2 horas | Duran 1 día de juego (24 min), y cada venta satura al mercader para evitar rutas infinitas |
| Derrota | «La vida llega a 0» | Dos modos: Crónica, con pérdida recuperable, y Juramento, con muerte definitiva |
| Inventario | 8 huecos | 8 rápidos y una mochila de 16 |
| Escenas | 11 | Se añaden 12 que faltaban |
| Fases | 3 | Se mantienen, con un prototipo previo |

**Confirmado por el equipo:** los modos de derrota y la duración de los precios. El motor se ha revisado para dos personas que empiezan de cero, y la recomendación se mantiene.

## Visión, pilares y bucle de juego

Empiezas talando para otro y acabas gobernando a quienes talan para ti, en un mundo donde los NPCs intentan lo mismo que tú. Es un sandbox RPG de gestión, 2D, para un jugador y sin final obligatorio.

Cuatro pilares deciden qué entra en el juego y qué se queda fuera:

1. **De las manos al mando.** Todo lo que el jugador ordena lo ha hecho antes con sus manos. Ninguna mecánica de gestión aparece sin su versión manual previa.
2. **El mundo no te espera.** Reyes y aspirantes comercian, ascienden, fundan e invaden aunque no estés mirando.
3. **El precio cuenta una historia.** Una subida del pan debe poder explicarse: sequía, guerra, caravana perdida o un acaparador.
4. **Piedra solemne, vida alegre.** El paisaje impone y la gente lo llena de color y humor.

### Bucle de juego

| Escala | Duración | Qué hace el jugador | Qué le empuja a seguir |
| --- | --- | --- | --- |
| Momento | 10 a 60 s | Talar, picar, cazar, hablar, vender | Herramienta algo más rápida, bolsa más llena |
| Día de juego | 24 min | Elegir ruta con los precios del día, cumplir un encargo, revisar puestos | Al amanecer: cobros, salarios y precios nuevos |
| Estación | 4 h | Adaptar cultivos, reservas y rutas a la cosecha o al invierno | Cambia lo que escasea y lo que da dinero |
| Rango | 1 a 12 h | Reunir dinero, estadísticas y habitantes | Verbos nuevos y otra forma de mirar el mapa |
| Partida | 25 a 35 h hasta rey | Fundar, crecer, independizarse | Créditos y continuación libre |

### Cómo se gana

No se gana: al coronarte rey se muestran los créditos y vuelves al mundo en el mismo instante. Para que después quede algo que hacer, la corona abre tres ambiciones opcionales y repetibles: unir los seis reinos por vasallaje, conquistarlos, o reconstruir la capital en ruinas del centro del mapa.

## Estilo visual y cámara

La mezcla de Souls y tono alegre casa si se reparte el trabajo: la arquitectura y el relieve son monumentales y severos, y la luz, la vegetación y la gente son cálidas.

**Matiz sobre la referencia.** Civilization 6 no es isométrico en sentido estricto: es 3D con cámara inclinada sobre hexágonos. Aquí se consigue la misma lectura en 2D con hexágonos dibujados ya achatados y con altura pintada.

### Reglas de arte

- **Escala.** Murallas, puentes y torres miden entre 4 y 8 veces la altura del personaje. Las casas, entre 1,5 y 2 veces.
- **Siluetas.** Cada capital se reconoce en negro sobre blanco. Bloques grandes, pocas ventanas, contrafuertes y escaleras desproporcionadas.
- **Color.** Paleta maestra de 48 colores. Piedra fría y poco saturada; vegetación, telas y tejados saturados. Cada reino tiene un color de acento propio.
- **Luz.** Amanecer y atardecer largos, niebla baja en los valles y rayos entre montañas. La noche es azul, nunca negra.
- **Vida.** Ropa tendida en una muralla colosal, gallinas en una escalinata imperial, un panadero que canta. Ese contraste es la identidad del juego.
- **Personajes.** Proporción simplificada, cabeza grande y sin detalle facial fino, como pedíais: el esfuerzo va al paisaje.

### Especificación técnica

| Elemento | Valor | Motivo |
| --- | --- | --- |
| Hexágono | Vértice arriba, 64 × 48 px | Filas cada 36 px, sin decimales |
| Escalón de altura | 16 px, 4 niveles | Relieve legible sin tapar al personaje |
| Personaje | Lienzo de 32 × 48 px | Medio hexágono de ancho |
| Zoom en 1080p | ×3, ×2 y ×1 | Siempre entero, para no deformar el píxel |
| Área visible en 1080p | 10, 15 o 30 hexágonos de ancho | Explorar, trabajar o gestionar |
| Oclusión | Edificios y copas se vuelven translúcidos delante del jugador | Problema típico de esta vista |

## Mapa

El mapa es un único mundo continuo de celdas hexagonales, agrupadas en comarcas también hexagonales. El personaje se mueve libremente, sin saltar de celda en celda: el hexágono ordena el terreno, los recursos y la construcción.

### Dos tamaños de hexágono

| Nivel | Tamaño | Para qué sirve |
| --- | --- | --- |
| Celda | 64 × 48 px; el personaje cruza 2,5 por segundo | Terreno, recursos, edificios, caminos, colisiones |
| Comarca | Radio de 16 celdas (817 celdas) | Dueño, bioma, peligro, recursos, carga del mundo y mapa de la tecla M |
| Mundo | Radio de 20 comarcas (1.261 comarcas, unos 1,03 millones de celdas) | Seis reinos y una zona central sin rey |

Las seis capitales forman un anillo a 12 comarcas del centro y a 12 de sus vecinas. En línea recta son unos 2 min 20 s a pie hasta la capital vecina y algo más de 4 min 30 s hasta la opuesta. El terreno alarga el viaje; los caminos y el caballo lo acortan.

Cada partida usa una semilla. Las posiciones de las capitales son fijas y el relieve, los ríos, los recursos y las ruinas son generados.

### Qué guarda cada celda

- **Terreno:** pradera, bosque, roca, arena, nieve, marisma, agua poco profunda, agua profunda.
- **Altura:** de 0 a 3. Un nivel se sube por la ladera; dos o más forman un acantilado y exigen escalera o rodeo.
- **Recurso:** tipo, cantidad y ritmo de regeneración.
- **Construcción:** nada, camino, muralla o parte de un edificio. Los edificios ocupan 1, 3 o 7 celdas.
- **Tránsito:** las celdas muy pisadas se convierten solas en sendero. El mundo dibuja las rutas comerciales reales.

| Superficie | Velocidad |
| --- | --- |
| Camino empedrado | 130 % |
| Sendero | 115 % |
| Pradera | 100 % |
| Bosque, arena | 80 % |
| Nieve, marisma | 60 % |
| Agua poco profunda | 40 % |

### Los seis reinos y el centro

Los nombres son provisionales. El jugador empieza en Valdorna, el reino más amable.

| Reino | Bioma | Recursos propios | Arquitectura | Carácter del rey |
| --- | --- | --- | --- | --- |
| Valdorna | Praderas y ríos | Lana fina, trigo, caballos | Acueductos y graneros colosales | Conciliador, teme la guerra |
| Peñahierro | Alta montaña | Plata, hierro, carbón | Fortalezas talladas en la roca | Orgulloso, paga bien a soldados |
| Sombraverde | Bosque antiguo | Resina noble, maderas nobles, hierbas | Torres unidas por raíces y puentes | Reservado, castiga la tala furtiva |
| Costasal | Costa y acantilados | Sal, pescado, tintes | Faros y diques gigantes | Mercader, rompe pactos por beneficio |
| Nevalta | Tundra | Pieles, ámbar | Salones semienterrados | Belicoso en invierno, hospitalario |
| Ocrería | Cañones y desierto | Azafrán, vidrio | Zigurats de adobe y patios | Erudito, obsesionado con las reliquias |
| La Corona Hundida (centro) | Ruinas y niebla | Reliquias, piedra antigua | Capital imperial derrumbada | Sin rey |

El centro cumple tres funciones: atajo peligroso entre reinos, fuente de reliquias y promesa visible desde lejos, porque su torre rota aparece en el horizonte del mapa.

### Regeneración y peligro

- Árbol común: 5 días de juego. Si se tala más del 70 % de una comarca, tarda el doble hasta replantar.
- Arbustos y plantas: 2 días, según estación.
- Vetas: no se regeneran en superficie; las minas construidas son inagotables, pero con rendimiento limitado por día.
- Cada comarca tiene un peligro de 0 a 5, que sube al alejarse de caminos y ciudades. Se ve en el mapa.

### Tiempo

Un día de juego dura 24 minutos reales, así que cada minuto real es una hora de juego. Las estaciones duran 10 días (4 h reales) y el año, 40.

- **Primavera:** crecen antes los recursos, nacen animales.
- **Verano:** viajes rápidos, riesgo de sequía.
- **Otoño:** cosecha doble, trigo barato.
- **Invierno:** los huertos producen la mitad, suben leña y comida, los lobos se acercan a las aldeas.

## Roles

Hay 12 roles, tres por grupo, y son distintos del rango. El **rol** es tu oficio y dice qué haces bien; el **rango** es tu posición social y dice qué te está permitido. Un rey puede ser herrero, y eso cambia cómo reina.

### Reglas comunes

- Empiezas como campesino, sin oficio. Eliges el primero al llegar a vecino.
- Desde maestre puedes añadir un segundo rol, que da la mitad de sus ventajas pasivas y no da su habilidad activa.
- Cambiar de rol cuesta 200 monedas y un día en el gremio. Las estadísticas se conservan.
- Cualquiera puede hacer cualquier tarea básica. El rol mejora; nunca bloquea.
- Los NPCs usan los mismos roles, así que contratar es elegir de la misma lista.

### Económicos: crean y mueven riqueza

| Rol | Ventaja pasiva | Habilidad activa | Contratado como NPC | Contrapartida |
| --- | --- | --- | --- | --- |
| Leñador o minero (se elige una rama) | +25 % de recursos de su rama; ve la calidad de árboles o vetas | **Golpe maestro:** acertar el ritmo tala o pica en la mitad de tiempo | Atiende leñeras o minas | Vende materia prima, lo más barato del mercado |
| Herrero | +1 nivel de calidad al craftear metal; repara gratis | **Temple:** minijuego breve que añade un rasgo al objeto | Atiende la herrería, mejora murallas y equipa a la guarnición | Depende del suministro de mineral y carbón |
| Comerciante | El margen de los mercaderes baja a la mitad; una fila más de mochila | **Regateo:** una vez al día por mercader, fija el precio durante 20 unidades | Lleva la tienda y las caravanas | Objetivo preferente de bandidos |

### Militares: protegen, exploran y conquistan

| Rol | Ventaja pasiva | Habilidad activa | Contratado como NPC | Contrapartida |
| --- | --- | --- | --- | --- |
| Guerrero | +20 % de daño cuerpo a cuerpo; gasta menos aguante | **Grito:** aturde a enemigos cercanos | Miliciano, escolta de caravanas, guardia | Su equipo se desgasta y cuesta mantenerlo |
| Montero | Ve huellas y peligro de comarca; +25 % de caza | **Trampa:** inmoviliza a una presa o enemigo | Caza, explora el mapa y avisa de invasiones | Débil en combate frontal |
| Caballero (exige rango de maestre) | Montado no pierde velocidad fuera de camino; aliados cercanos con +10 de moral | **Carga:** derriba una línea | Lidera un pelotón | Está sujeto a honor: atacar a civiles le quita sus ventajas 5 días |

### Sociales: organizan a la gente

| Rol | Ventaja pasiva | Habilidad activa | Contratado como NPC | Contrapartida |
| --- | --- | --- | --- | --- |
| Campesino (inicial) | Los huertos rinden +20 %; el pueblo llano te ofrece misiones y rumores | **Echar una mano:** trabaja en un puesto ajeno y duplica su producción mientras estás | Atiende huerto, granja y horno | Los nobles pagan peor sus misiones |
| Senescal | Los salarios bajan un 10 %; puede encargar tareas en cola larga | **Bando:** orden a todo el asentamiento durante un día | Gobierna el asentamiento cuando no estás | Sin bonificación si trabaja con sus manos |
| Rey (exige rango de rey) | Cobra impuestos, firma tratados, declara guerras | **Decreto:** una ley activa por estación | No se contrata: se vasalla | Su muerte o ausencia provoca crisis; es objetivo de asesinos |

### Religiosos: sostienen la moral y tocan lo antiguo

| Rol | Ventaja pasiva | Habilidad activa | Contratado como NPC | Contrapartida |
| --- | --- | --- | --- | --- |
| Clérigo | La felicidad de tu asentamiento sube 10 puntos | **Bendición:** un puesto o pelotón rinde +25 % un día | Atiende la capilla, media en revueltas | Vive de donativos: no puede cobrar por bendecir |
| Boticario | Crea remedios; la comida cura +50 % | **Cura de campo:** levanta a un aliado caído | Atiende la enfermería y frena epidemias | Necesita hierbas de varios reinos |
| Reliquiero | Detecta ruinas y lee piedras antiguas | **Eco:** revela cómo era un lugar en ruinas, con pasos ocultos | Restaura ruinas para tu reino y atrae peregrinos | Las reliquias pesan y atraen a otros buscadores |

La fe es inventada y sin nombres reales: **la Lumbre**, un culto al fuego del hogar que mantiene encendidas las hogueras del mundo. Une el tono alegre con el guiño a Souls y evita representar una religión existente.

## Progresión

Hay cinco rangos y una ruptura central: al fundar tu campamento sigues siendo de rango bajo, como proponíais, pero ya asciendes dentro de tu propia tierra.

![Progresión de campesino a rey](img/progresion.png)

El dinero compra el ascenso, pero nunca basta solo: también se piden estadísticas y habitantes.

### Requisitos y recompensas

| Rango | Dinero | Otros requisitos | Qué se desbloquea | Horas acumuladas (objetivo) |
| --- | --- | --- | --- | --- |
| Campesino | 0 | Ninguno | Verbos manuales, misiones de 1 a 3 comarcas | 0 |
| Vecino | 300 | Una estadística a 15 | Rol, un ayudante, compra de la carta de fundación | 1 a 1,5 |
| Maestre | 4.000 | Aldea (8 habitantes), una estadística a 30 | Segundo rol, puestos avanzados, caravanas pequeñas | 6 a 8 |
| Señor | 8.000 | Villa (40 habitantes), dos estadísticas a 50, Liderazgo a 30 | Ejército, murallas, vasallos menores | 14 a 18 |
| Rey | 25.000 | Ciudad (100 habitantes), Liderazgo a 60, 5 días sin déficit, dos reyes que te reconozcan | Reino, leyes, guerra, créditos | 25 a 35 |

El campamento se funda sobre las 3 a 4 horas. Todas las cifras de tiempo son objetivos de diseño y hay que ajustarlas jugando.

### El tributo: por qué coronarse importa

Hasta que eres rey, el reino de origen cobra el 10 % de los ingresos de tu asentamiento a cambio de protección. Proclamarte rey corta ese tributo y da a tu antiguo soberano un motivo para declararte la guerra. Así la coronación es una decisión política además de una compra.

Si no logras el reconocimiento de dos reyes, hay otra vía: ganar una guerra defensiva contra tu antiguo reino.

### Los primeros 30 minutos

1. **Minuto 0.** Despiertas en un jergón. Tu casero reclama 20 monedas antes de la noche.
2. **Minuto 2.** Coges un hacha gastada, talas tres árboles y aprendes a moverte y a recolectar.
3. **Minuto 6.** Vendes la leña y se abre el libro de mercado con sus primeros precios.
4. **Minuto 10.** Una vecina paga mejor por antorchas que por leña: primer crafteo.
5. **Minuto 15.** El tablón ofrece un encargo a dos comarcas. Primera salida fuera de la muralla.
6. **Minuto 22.** Desde una loma se ve la torre rota de la Corona Hundida.
7. **Minuto 28.** Pasa el cortejo de un aspirante NPC que ayer era campesino, como tú.

## Asentamiento y NPCs

Un puesto se compra vacío, se ocupa con una persona y desde entonces produce solo. El jugador puede sustituir a cualquiera de sus trabajadores en cualquier momento.

### Fundación

La carta de fundación cuesta 1.500 monedas y exige elegir una comarca libre a 4 o más de cualquier capital. El bioma elegido decide qué puestos rinden mejor. Se coloca una hoguera, que es el centro del asentamiento y el punto de reaparición.

| Nivel | Nombre | Habitantes | Puestos | Aspecto |
| --- | --- | --- | --- | --- |
| 1 | Campamento | 1 a 7 | 3 | Tiendas, hoguera, empalizada parcial |
| 2 | Aldea | 8 | 6 | Madera y paja, primer camino |
| 3 | Pueblo | 20 | 12 | Piedra baja, mercado, capilla |
| 4 | Villa | 40 | 20 | Muralla, torre, plaza |
| 5 | Ciudad | 100 | 35 | Castillo monumental y barrios |

### Puestos iniciales

Margen por día de juego a precio base, ya descontado el salario y sin contar la comida.

| Puesto | Coste | Consume al día | Produce al día | Salario | Margen |
| --- | --- | --- | --- | --- | --- |
| Leñera | 120 | Nada | 20 madera | 12 | +28 |
| Mina | 200 | Nada | 12 mineral de hierro | 15 | +45 |
| Huerto | 100 | Nada | 12 trigo | 10 | +26 |
| Carbonera | 150 | 12 madera | 10 carbón | 10 | +6 |
| Horno | 150 | 10 trigo | 10 pan | 12 | +8 |
| Herrería | 400 | 10 mineral, 5 carbón | 5 lingotes | 25 | +15 |
| Tienda | 300 | Tus excedentes | Ventas de hasta 150 monedas | 18 | Según género |

Los puestos de transformación ganan poco al principio a propósito. Su valor está en alimentar el siguiente eslabón: dos lingotes y dos de madera cuestan 48 y se convierten en un hacha de 70. Un trabajador que gana experiencia llega a producir un 50 % más.

Más adelante se añaden: taberna (atrae candidatos), casa, almacén, capilla, enfermería, establo, taller, cantera, puerto, academia, cuartel, torre y embajada.

### Contratar

- Los candidatos aparecen en tabernas, caminos y misiones. Tienen nombre, rol, tres estadísticas visibles, un rasgo bueno y uno malo.
- Cada habitante come un pan al día o su equivalente, necesita una cama y tiene una felicidad de 0 a 100.
- Por debajo de 30 trabaja a la mitad; por debajo de 10 se marcha o se une a un rival.
- Los salarios se pagan al amanecer. Tres impagos seguidos provocan una huelga.
- Ejemplos de rasgos: madrugador, tacaño, supersticioso, cantarín (sube la felicidad vecina), manos largas (roba un poco), memorioso (enseña más rápido).

### NPCs que juegan a lo mismo

Hay tres clases de NPC, y solo los que están cerca se simulan al detalle:

| Clase | Cantidad | Qué hacen |
| --- | --- | --- |
| Reyes | 6 | Fijan impuestos, pactan, invaden según su carácter |
| Aspirantes | 12 | Siguen tus mismas reglas: trabajan, ascienden, fundan y pueden coronarse |
| Población | Unos 1.500 | Trabajan, compran, viajan; pueden ser contratados |

Los aspirantes tienen dinero real, un objetivo y memoria de lo que les has hecho. Compiten por candidatos y por mercados, y pueden ser socios, vasallos o enemigos. Como máximo dos reinos nuevos fundados por NPCs conviven a la vez, para que el mapa no se fragmente.

Se calculan con tres niveles de detalle:

1. **Cercano** (tu comarca y las seis vecinas): personas completas, con rutas y animación.
2. **Regional** (tu reino actual): una actualización por hora de juego, sin rutas.
3. **Lejano** (resto del mundo): un balance al día con producción, consumo, dinero y sucesos.

Al acercarte, el juego reconstruye a las personas a partir de ese balance. Las reglas económicas son iguales en los tres niveles; solo cambia la precisión.

## Economía, mercado y crafteo

Los precios salen de existencias reales y cambian por motivos que el jugador puede averiguar. La moneda es única en todo el mundo para que el libro de mercado se lea de un vistazo.

### Cuánto duran los precios

Los precios base duran **un día de juego**, que son 24 minutos reales, y se renuevan en todos los reinos al amanecer. La pausa detiene el reloj.

- Al entrar en un reino, el libro anota sus precios base, válidos hasta el próximo amanecer.
- Después, la entrada queda en gris con la marca «sin confirmar» y el último precio conocido. Para confirmarla hay que volver.
- De un día para otro, un precio base se mueve como máximo un 15 %, salvo por un suceso. Así un precio de ayer sigue orientando, y uno de hace diez días es una apuesta.
- La hora de salida importa: la capital vecina está a unos 2 min 20 s en línea recta y la opuesta a más de 4 min 30 s. Quien parte de noche puede llegar con precios nuevos.
- Los rumores de taberna y los mensajeros actualizan un solo producto sin tener que viajar.

### Cómo se forma un precio

Precio base del reino = valor del producto × escasez × región × suceso

| Factor | Rango | Ejemplo |
| --- | --- | --- |
| Escasez | 0,5 a 2 | Depósitos medio vacíos suben el precio |
| Región | 0,7 a 1,8 | 0,7 donde se produce; 1,8 en el reino opuesto |
| Suceso | 0,6 a 2,5 | Sequía, guerra, boda real, caravana perdida |

El mercader te vende al 115 % de ese precio y te compra al 85 %. La estadística de Comercio acerca ambos a 105 % y 95 %.

### Saturación: la pieza que faltaba

Con precios fijos durante todo un día, bastaría repetir la mejor ruta hasta el amanecer para hacerse rico. Por eso cada venta baja el precio de ese mercader, y cada compra lo sube:

- 0,5 % por unidad en productos comunes y 1 % en los exclusivos.
- Límite del 50 % hacia abajo y del 200 % hacia arriba.
- Cada día recupera el 20 % de la diferencia.

**Ejemplo común.** Vender 100 de madera de golpe da unas 134 monedas, en lugar de 170.

**Ejemplo exclusivo.** Comprar 33 de azafrán en Ocrería cuesta unas 1.250 monedas, y venderlas en el reino opuesto da unas 1.730. El beneficio ronda las 480, y llevar más unidades ya no lo mejora. Eso empuja a diversificar la carga.

### Valores base

| Producto | Valor | Tipo |
| --- | --- | --- |
| Madera, piedra | 2 | Común |
| Trigo | 3 | Común |
| Carbón | 4 | Común |
| Mineral de hierro, pan | 5 | Común |
| Lingote de hierro | 22 | Elaborado |
| Hacha de hierro | 70 | Elaborado |
| Sal | 10 | Exclusivo de Costasal |
| Lana fina | 14 | Exclusivo de Valdorna |
| Resina noble | 18 | Exclusivo de Sombraverde |
| Pieles | 25 | Exclusivo de Nevalta |
| Plata | 30 | Exclusivo de Peñahierro |
| Azafrán | 40 | Exclusivo de Ocrería |

### De dónde sale y a dónde va el dinero

- **Entra** por misiones, venta a mercaderes (que tienen caja limitada y la reponen cada día) e impuestos.
- **Sale** por salarios, comida, reparaciones, ascensos, tributo, construcción y ejército.
- Si el dinero total del mundo crece más de un 3 % cada 5 días, los reyes suben impuestos y encargan obras.

### Crafteo

El crafteo es una lista, sin malla ni colocación. A la izquierda están las recetas; en el centro, los ingredientes con lo que tienes y lo que falta; a la derecha, el resultado y la calidad esperada.

- Las recetas posibles salen primero. Se filtra por «puedo hacerlo ahora» y por categoría.
- Al tocar un ingrediente que falta, el juego dice dónde se consigue y a qué precio lo anotaste.
- Los ingredientes del almacén cuentan si estás en tu asentamiento.
- A mano se hacen las recetas básicas. El resto pide estación: hoguera, banco, fragua, telar, botica o altar.
- Las recetas se descubren por estadística, por libros, por maestros o al conseguir un ingrediente nuevo.
- Cinco calidades: tosca, común, buena, excelente y magistral. Cada nivel añade un 15 % de durabilidad y eficacia.
- Un objeto puede recibir un rasgo regional: templado en Peñahierro, teñido en Costasal.

| Receta inicial | Ingredientes | Estación |
| --- | --- | --- |
| Antorcha | 1 madera, 1 resina común | A mano |
| Hacha de piedra | 2 madera, 3 piedra | A mano |
| Carbón (5) | 6 madera | Hoguera |
| Lingote de hierro | 2 mineral, 1 carbón | Fragua |
| Hacha de hierro | 2 lingotes, 2 madera | Fragua |
| Pan | 1 trigo | Horno |
| Remedio | 3 hierbas, 1 agua | Botica |
| Peto de cuero | 6 cuero, 2 hilo | Banco |

## Estadísticas, vida y derrota

### Estadísticas

Hay ocho estadísticas de 0 a 100, y suben al practicarlas o al cumplir misiones de su rama.

| Estadística | Sube al | Efecto continuo |
| --- | --- | --- |
| Tala | Talar, trabajar madera | Velocidad y madera extra |
| Minería | Picar, trabajar piedra | Velocidad y mineral extra |
| Artesanía | Craftear, reparar | Calidad y ahorro de material |
| Comercio | Vender con beneficio, descubrir precios | Mejores márgenes |
| Combate | Vencer, bloquear, entrenar | Daño y vida máxima |
| Supervivencia | Cazar, recolectar, explorar | Más comida, sigilo, viaje por terreno difícil |
| Liderazgo | Contratar, resolver conflictos, mandar | Más habitantes, ejércitos y encargos a la vez |
| Fe | Ritos, curar, restaurar ruinas | Moral, remedios y reliquias |

**Curva.** Pasar del nivel n al siguiente cuesta 20 + 2n puntos. Llegar a 25 pide 1.100 puntos; a 50, 3.450; a 75, 7.050, y a 100, 11.900.

**Efecto.** Cada punto de una estadística de recolección da un 0,5 % de velocidad y un 1 % de probabilidad de obtener una unidad extra. A nivel 100, talar pasa de 6 a 4 segundos y siempre da extra.

**Contra la repetición.** La misma tarea da la mitad de puntos a partir de 30 repeticiones en un día. Las misiones dan entre 50 y 300 puntos.

### Árbol de estadísticas

El árbol tiene ocho ramas con cuatro nodos cada una, en los niveles 25, 50, 75 y 100. En cada nodo se elige una de dos ventajas: 64 posibles, 32 por partida. Es fácil de leer y da partidas distintas.

Ejemplo de Tala:

| Nivel | Opción A | Opción B |
| --- | --- | --- |
| 25 | **Leña limpia:** +1 madera por árbol | **Mano ligera:** la herramienta dura el doble |
| 50 | **Caída dirigida:** el árbol derriba a los vecinos pequeños | **Replantar:** cada árbol talado deja un brote |
| 75 | **Cuadrilla:** los leñadores cercanos trabajan +20 % | **Ojo de savia:** resina noble en cualquier bosque |
| 100 | **Tala mayor:** árboles milenarios | **Pacto del bosque:** el bosque se regenera al doble |

### Vida y armadura

Se empieza con 50 de vida y 0 de armadura, y el máximo es 200 de vida:

- 50 iniciales.
- 1 por cada punto de Combate, hasta 100.
- Hasta 50 por misiones singulares y reliquias.

Daño recibido = daño × 100 / (100 + armadura)

| Conjunto | Armadura | Daño que evita | Coste en movilidad |
| --- | --- | --- | --- |
| Harapos | 0 | 0 % | Ninguno |
| Cuero | 20 | 17 % | Ninguno |
| Cota de malla | 50 | 33 % | Esquiva más corta |
| Placas | 100 | 50 % | Velocidad −10 % |
| Regia | 140 | 58 % | Velocidad −10 %, muy visible |

La vida no se regenera en combate. Fuera de él se recupera comiendo, durmiendo o con remedios. La armadura se desgasta y pierde valor por debajo del 25 % de durabilidad.

### Qué ocurre al llegar a 0

Vuestro texto dice que se pierde cuando la vida llega a 0, pero no qué pasa después. En un sandbox de 30 horas, borrar la partida por un lobo sería excesivo. Hay dos modos, que se eligen al crear la partida:

| Modo | Al morir | Para quién |
| --- | --- | --- |
| **Crónica** (por defecto) | Despiertas en tu última hoguera un día después. Tu bolsa y el 10 % de tus monedas quedan donde caíste hasta que las recojas o alguien las encuentre | Quien quiere ver crecer su reino |
| **Juramento** | La partida termina y se guarda como crónica legible | Quien busca tensión |

En el modo Crónica, un aspirante puede encontrar tu bolsa antes que tú. Si vuelves a morir sin recuperarla, se pierde.

Perder el reino tampoco termina la partida. Un rey destronado pasa a **pretendiente**: conserva estadísticas, equipo y seguidores leales, y puede recuperar el trono.

## Combate, enemigos e invasiones (fase 2)

El combate es en tiempo real, breve y basado en leer al rival. Todo este bloque llega en la fase 2; en la fase 1 la fauna huye, la caza se hace con trampas y no existe la derrota.

### Combate personal

- **Verbos:** golpe ligero, golpe cargado, bloqueo, esquiva y uso del objeto rápido.
- **Aguante:** 100 puntos. Esquivar gasta 25; un golpe ligero, 12; uno cargado, 30. Se recuperan 30 por segundo tras 0,6 s sin gastar.
- **Avisos:** cada enemigo anuncia el ataque con una pose y un destello durante 0,4 a 0,9 s.
- **Bloqueo justo:** cubrirse en los últimos 0,15 s abre la guardia del rival.
- **Rendición:** por debajo del 20 % de vida, muchos humanos se rinden. Se les puede perdonar, cobrar rescate, reclutar o entregar. La decisión afecta a tu fama.

| Arma | Papel | Punto débil |
| --- | --- | --- |
| Espada y escudo | Equilibrio, bloqueo fiable | Poco daño |
| Lanza | Distancia, frena cargas | Lenta de cerca |
| Hacha o maza | Rompe armadura y escudos | Gasta mucho aguante |
| Arco o ballesta | Distancia y caza | Munición e indefensión de cerca |
| Herramienta de trabajo | Siempre la llevas encima | La mitad de daño |

### Enemigos

| Enemigo | Vida | Daño | Comportamiento | Botín | Peligro |
| --- | --- | --- | --- | --- | --- |
| Lobo | 30 | 8 | Rodea en manada, teme al fuego | Piel, carne | 1 |
| Jabalí | 45 | 14 | Embiste en línea recta | Carne, colmillo | 1 |
| Oso | 140 | 28 | Defiende su territorio, avisa antes | Piel grande | 3 |
| Furtivo o bandido | 50 | 10 | Embosca caravanas, huye si pierde | Monedas, género robado | 2 |
| Capitán bandido | 120 | 20 | Dirige un campamento, negocia | Mapa, arma única | 3 |
| Guerrero de un reino | 80 | 16 | Patrulla y persigue delitos | Equipo del reino | 3 |
| Caballero | 160 | 26 | Carga, duelo con honor | Placas, rescate | 4 |
| Buscador de reliquias | 90 | 22 | Compite contigo en las ruinas | Reliquias menores | 4 |
| Guardián de piedra | 400 | 40 | Coloso lento del centro del mapa | Reliquia mayor | 5 |
| Rey | 200 | 30 | Lucha con su guardia y se rinde | Tratado, tributo o corona | 5 |

### Ejército

Las unidades forman pelotones de 10. Lancero vence a caballería, caballería vence a arqueros y arqueros vencen a lanceros.

| Unidad | Reclutar | Coste al día | Requisito |
| --- | --- | --- | --- |
| Milicia | 15 | 2 | Ninguno; deja su puesto vacío |
| Lancero | 60 | 5 | Cuartel |
| Arquero | 80 | 6 | Cuartel y campo de tiro |
| Caballería | 250 | 15 | Establo |
| Mercenario de otro reino | 0 | 20 | Taberna y buena relación con ese reino |
| Ingenio de asedio | 600 | 25 | Taller |

Un ejército tiene moral de 0 a 100. Baja con las bajas, el hambre y el invierno; por debajo de 20 se retira. Liderazgo decide cuántos pelotones mandas: uno en nivel 30 y uno más cada 10 niveles, hasta ocho.

### Invasiones, paso a paso

1. **Motivo.** Tributo roto, frontera, reclamación, insulto o saqueo. Atacar sin motivo hunde la relación con todos los reinos.
2. **Declaración.** Un heraldo avisa con 2 días de juego (48 min reales). Da tiempo a pactar, pagar, fortificar o pedir ayuda.
3. **Marcha.** El ejército se mueve por el mapa y se puede ver, hostigar o cortar sus suministros.
4. **Batalla.** Hasta 60 combatientes por bando en pantalla. Los demás entran como refuerzos.
5. **Resolución.** Si no estás, se calcula con fuerza, moral, murallas y mando, y recibes el informe.
6. **Desenlace.** El vencedor elige saqueo, tributo, vasallaje o anexión de comarcas.

Ninguna invasión puede llegar antes de que tu asentamiento sea Pueblo, y hay 10 días de tregua tras cada una. Defenderte también sirve para demostrar que mereces la corona.

## Misiones y sucesos

Las misiones nacen de necesidades reales del mundo: si un reino se queda sin sal, alguien pide sal. Así no se agotan y cumplirlas cambia los precios.

| Distancia | Comarcas | Recompensa | Ejemplo |
| --- | --- | --- | --- |
| Cercana | 1 a 3 | 30 a 80 monedas | Llevar 20 de leña a la panadera |
| Media | 4 a 10 | 100 a 300 | Escoltar una caravana, encontrar a un aprendiz perdido |
| Lejana | 11 a 24 | 400 a 1.200 | Negociar la paz entre dos reyes, recuperar una reliquia |

Tipos: entregar, fabricar, cazar, explorar, escoltar, negociar, investigar, restaurar y sabotear. Cada misión suma dinero, puntos de estadística y fama en el reino. Caducan, y si no la haces tú puede hacerla un aspirante.

**Encargos propios.** Desde el rango de vecino puedes colgar tus propias misiones en el tablón y pagar a NPCs para que las hagan.

### Fama

Cada reino te valora de −100 a 100. Con más de 50 hay mejores precios y acceso a la corte; por debajo de −50, la guardia te persigue.

### Sucesos del mundo

Sequía, plaga, boda real, feria, eclipse, nevada súbita, revuelta, descubrimiento de una veta, peregrinación, epidemia y sucesión de un rey. Como máximo hay un suceso mayor activo por reino, y siempre se anuncia con rumores antes de empezar.

## Controles

La propuesta para destacar es un solo gesto que sirve toda la partida: **toca para hacerlo tú, mantén para encargarlo**. Las referencias separan manejar a una persona de gestionar un reino; aquí ambas cosas comparten botón.

### Qué hacen las referencias

| Juego | Cómo se controla | Qué aprender | Qué mejorar |
| --- | --- | --- | --- |
| [Anno 1800](https://shacknews.com/article/111231/pc-controls-and-keyboard-shortcuts-in-anno-1800) | Modos por tecla: construir (B), copiar (C), mover (M), mejorar (U), plano (V) | Copiar y planificar ahorra mucho trabajo | Muchos modos que memorizar; no hay personaje |
| [RimWorld](https://rimworldwiki.com/wiki/Controls) | Selección y menú con clic derecho; Mayús encadena órdenes; pausa y tres velocidades | Cola de órdenes y pausa táctica | Todo pasa por menús de texto |
| [Songs of Syx](https://songsofsyx.com/wiki/index.php/Hotkey) | WASD, velocidades de 1 a 4, minimapa y teclas configurables | Escala enorme con pocas teclas | No encarnas a nadie |
| [Mount & Blade II](https://www.bisecthosting.com/blog/mount-blade-bannerlord-controls-pc-xbox-playstation-controller-keyboard-mouse) | Acción directa; grupos con números y órdenes con F1 a F8 | Mandas y luchas a la vez | Menús de órdenes anidados en plena batalla |
| [The Guild 3](https://vaporlens.app/app/311260/the_guild_3) | Gestión de personajes mediante paneles | Muchas acciones sociales | Los jugadores llaman a su interfaz torpe y confusa |
| Imperium Civitas | Constructor de ciudades clásico, con ratón | Colocación directa | No hemos encontrado una fuente fiable de sus controles |

### El gesto: hazlo o encárgalo

Apuntas a un árbol. Si tocas **E**, lo talas. Si mantienes **E**, se abre una rueda pequeña con quién puede hacerlo y cuánto. El mismo gesto crece con tu rango:

| Rango | Tocar E | Mantener E |
| --- | --- | --- |
| Campesino | Talo este árbol | Pido ayuda a un vecino a cambio de un favor |
| Vecino | Talo este árbol | Mi ayudante tala este árbol |
| Maestre | Talo este árbol | La cuadrilla tala esta zona (arrastrando) |
| Señor | Golpeo a este bandido | El pelotón limpia este campamento |
| Rey | Hablo con este heraldo | Mi embajador negocia por mí |

En el mapa de la tecla M funciona igual: tocar una comarca marca la ruta para ir tú; mantener envía a alguien.

### Otras cuatro ideas propias

1. **Toques de cuerno.** Mantener Q abre tres órdenes: seguidme, aguantad, adelante. Sirven para ayudantes, caravanas y ejércitos, y se dan sin parar de moverse.
2. **Cuaderno de encargos.** Todo lo encargado aparece como una lista con quién, qué y cuánto falta. Se reordena arrastrando.
3. **Libro de mercado en la mano.** Se consulta caminando, en media pantalla. Fijar un producto hace que su precio aparezca junto a él en el mundo.
4. **Catalejo de gestión.** Tab aleja la cámara sin cambiar de escena: el personaje sigue ahí, visible. Fuera de tu asentamiento solo funciona cerca de ti.

### Teclado, ratón y mando

Todas las teclas se pueden cambiar. El juego entero debe poder jugarse con mando desde la fase 1.

| Acción | Teclado y ratón | Mando |
| --- | --- | --- |
| Moverse | WASD | Palanca izquierda |
| Correr | Mayús | Pulsar palanca izquierda |
| Interactuar / encargar | E / mantener E | A / mantener A |
| Usar herramienta o atacar | Clic izquierdo | RT |
| Bloquear o apuntar | Clic derecho | LT |
| Esquivar | Espacio | B |
| Toques de cuerno | Mantener Q | Mantener LB |
| Objeto rápido | 1 a 8 o rueda del ratón | Cruceta izquierda y derecha |
| Zoom | Ctrl + rueda | Palanca derecha arriba y abajo |
| Catalejo de gestión | Tab | Y |
| Inventario y crafteo | I / C | X / mantener X |
| Mapa | M | Botón Vista |
| Libro de mercado | B | Cruceta arriba |
| Misiones y encargos | J | Cruceta abajo |
| Estadísticas | K | Desde el menú |
| Pausa táctica, solo en catalejo | P | Pulsar palanca derecha |
| Velocidad ×1, ×2, ×3, solo en catalejo | Coma y punto | RB |
| Menú | Esc | Botón Menú |

En catalejo, clic izquierdo coloca o selecciona, clic derecho cancela, R rota y Ctrl + clic copia un puesto.

### Cómo sabremos si funciona

Cinco personas que no conozcan el juego deben encargar una tarea en su primer intento, sin leer ayuda, en menos de 20 segundos. Si fallan más de dos, el gesto se rediseña antes de seguir.

## Escenas y HUD

Vuestra lista cubre lo esencial. Faltaban 12 pantallas, y las dos de mercado se separan con nombres distintos: **Libro de mercado** (consultar) y **Tienda** (comprar y vender).

### Pantalla de gameplay

![Esquema del HUD](img/hud.png)

Se respeta vuestra distribución y se añaden aguante, fecha, monedas y encargos. Los elementos sin uso se atenúan a los 5 segundos. El HUD se puede escalar del 75 % al 150 %.

**Inventario.** La barra de 8 huecos es la rápida. Detrás hay una mochila de 16 huecos, ampliable a 32, con pilas de 20 unidades en materiales. Sin mochila, 8 huecos obligarían a volver a casa cada pocos minutos.

### Pantallas que ya teníais

| Pantalla | Se mantiene | Se completa con |
| --- | --- | --- |
| Inicio | Iniciar, seleccionar partida, ajustes, salir | «Continuar» carga la última partida; si no hay ninguna, el botón pasa a «Nueva partida». Créditos |
| Ajustes | Sonido, brillo, resolución, modo de ventana | Pestañas de controles, idioma, juego y accesibilidad; volumen por canales; sincronización vertical |
| Selector de partida | Elegir y cargar | Miniatura, rango, día, horas jugadas y modo; borrar con confirmación; aviso de versión |
| Mapa (M) | Reinos cercanos y recursos | Niebla en lo no visitado, filtros por recurso, peligro, dueño y precio; ruta con tiempo estimado; marcadores |
| Escape | Continuar, ajustes, guardar, cargar, salir | «Guardar y salir» como opción principal; salir sin guardar pide confirmación y dice cuándo se guardó por última vez |
| Comerciante | NPC en el centro, diálogo grande a la izquierda | Opciones a la derecha: tienda, rumores, encargos, regatear, contratar |
| Libro de mercado | Precios por reino visitado | Caducidad visible, tendencia, mejor compra y venta, filtro por lo que llevas |
| Tienda | Comprar y vender | Dos columnas, precio con saturación al mover la cantidad, caja del mercader, comparación con otros reinos |
| Crafteo | Objetos y recetas | Filtro «puedo hacerlo», origen de lo que falta, cola de fabricación |
| Estadísticas | Árbol sencillo | Ocho ramas, vista de rol y rango, próximo requisito |

### Pantallas que faltaban

1. **Nueva partida:** nombre, aspecto, modo Crónica o Juramento, semilla y dificultad por bloques.
2. **Inventario y equipo:** mochila, armadura, herramientas y personaje visible.
3. **Diálogo general:** la misma base que la del comerciante, para cualquier NPC.
4. **Asentamiento:** puestos, trabajadores, existencias, dinero y felicidad.
5. **Construcción:** se abre desde el catalejo, con coste y alcance sobre el mapa.
6. **Contratación:** comparar candidatos, salario, rasgos y puesto.
7. **Misiones y encargos:** los que haces y los que has mandado.
8. **Gremio:** elegir y cambiar de rol, comprar rango.
9. **Diplomacia y reino:** relaciones, tratados, leyes e impuestos (fase 2).
10. **Ejército y parte de batalla** (fase 2).
11. **Derrota:** qué perdiste, dónde quedó y qué ocurrió mientras tanto (fase 2).
12. **Coronación y créditos:** resumen ilustrado de tu crónica y vuelta inmediata al mundo.

Además, una pantalla de carga con consejos y autoguardado visible.

### Guardado

Se guarda solo al dormir, al entrar en una ciudad y cada 10 minutos, en tres copias rotatorias aparte de las manuales. En modo Juramento hay una única partida.

### Accesibilidad mínima

Tamaño de texto, tres paletas para daltonismo, «mantener» sustituible por «pulsar dos veces», reducción de temblor y destellos, subtítulos de sonidos importantes y pausa en cualquier momento.

## Motor de desarrollo

Recomendamos **Godot 4.8 con C#**, y que la simulación del mundo sea una biblioteca de C# que no dependa del motor. Las referencias muestran que lo difícil de este género es simular mucha gente y muchos bienes, algo que ningún motor comercial trae hecho.

### Con qué se hicieron las referencias

| Juego | Tecnología | Qué nos enseña |
| --- | --- | --- |
| Anno 1800 | [Motor propio de Ubisoft Mainz](https://anno-union.com/devblog-the-anno-engine/), que evoluciona desde Anno 1701 (2006), con editor de islas propio | Pensado para muchos objetos, mapa cambiante y cámara alta. No está a la venta ni al alcance de un equipo pequeño |
| RimWorld | Nació en Unity. Desde la [versión 1.7, del 3 de diciembre de 2026](https://ludeon.com/blog/2026/12/update-1-7-is-out-now/), usa Waylith, motor propio en C# sobre el framework [BRUTAL](https://www.gamingonlinux.com/2026/10/brutal-the-framework-behind-rimworlds-waylith-engine-releases-its-source-code/) | Ludeon mide entre 2 y 4 veces más velocidad. Un motor comercial bastó para triunfar; cambiarlo fue posible años después |
| Songs of Syx | [Java y LWJGL 3](https://jvm-gaming.org/t/songs-of-syx-2019/57797), sin motor comercial, [una sola persona](https://rpgcodex.net/article.php?id=11952) | El 2D sencillo permite dedicar el esfuerzo a simular grandes poblaciones |
| Mount & Blade II | [Motor propio](https://taleworlds.com/en/Games/Bannerlord/Blog/25) con diseño orientado a datos; [scripts en C#](https://taleworlds.com/en/Games/Bannerlord/Blog/47) | Núcleo rápido y reglas de juego en C#, que además facilita los mods |
| The Guild 2 y 3 | The Guild 2, [Gamebryo](https://en.wikipedia.org/wiki/The_Guild_2). The Guild 3, el motor de Darksiders según [un foro que cita la web oficial](https://steamcommunity.com/app/311260/discussions/0/135511757694750105/); dato sin confirmar | Un motor ajeno al género no resuelve ni la interfaz ni la IA |
| Imperium Civitas | [Haemimont Games, 2006](https://en.wikipedia.org/wiki/Glory_of_the_Roman_Empire). No hemos podido confirmar su motor; su sucesor, Imperium Romanum, figura con el [motor propio Sol](https://www.mobygames.com/group/19234/3d-engine-sol/) | Un estudio especializado amortiza su tecnología entre muchos juegos |

**Conclusión:** no merece la pena copiar sus motores. Sí merece copiar tres decisiones: simulación separada del dibujo, datos fuera del código y C# como lenguaje de reglas.

### Comparación para este juego

| Criterio | Godot 4.8 (C#) | Unity 6 | BRUTAL o motor propio |
| --- | --- | --- | --- |
| 2D y hexágonos | [Celdas hexagonales, datos por celda y orden por altura](https://docs.godotengine.org/de/4.3/_sources/tutorials/2d/using_tilesets.rst.txt) integrados | [Tilemap hexagonal](https://docs.unity.com/en-us/engine/6000.7/manual/unity2d/tilemaps/hexagonal-tilemap) integrado | Hay que construirlo |
| Interfaz con muchos paneles | Muy buena: el propio editor usa ese sistema | Buena | Hay que construirla |
| Licencia | [MIT](https://godotengine.org/license/): el juego es vuestro y basta incluir el aviso | [Gratis hasta 200.000 $ anuales](https://ai-game.dev/blog/unity-pricing-unreal-royalties-2026); después, Pro a 2.310 $ por puesto y año | BRUTAL es gratis con atribución; no es un motor completo |
| Consolas | Plantillas donadas en diciembre de 2026, [previstas para 2027; el soporte de C# no está confirmado](https://ai-game.dev/blog/godot-console-porting-free) | Vía madura | Trabajo propio |
| Ecosistema | Menor | El mayor en tienda de recursos y tutoriales | Mínimo |

**Por qué Godot para dos personas sin experiencia:** es ligero, no pide cuenta ni licencia, tiene el 2D y los hexágonos de serie, y sus escenas se guardan como texto, lo que facilita trabajar con GitHub y revisar cambios. Su punto débil es que hay menos tutoriales que en Unity, sobre todo de C#.

**Cuándo elegir Unity:** si salir en consola el primer día fuera innegociable. Las reglas del mundo, al ser C# puro, se podrían llevar de un motor al otro.

### Precauciones con Godot

- La 4.8 [salió el 10 de diciembre de 2026 y exige .NET 10](https://shattered.io/godot-4-8-apple-vision-pro-export-net-10-xr-game-engine-dec-12/). Conviene fijar la versión exacta en el repositorio y actualizar solo entre fases.
- Un solo lenguaje, C#, para no aprender dos a la vez. Muchos tutoriales usan GDScript: las ideas valen igual, y la documentación oficial suele dar los ejemplos en ambos.
- La documentación avisa de que [decenas de miles de instancias procesadas en cada fotograma](https://docs.godotengine.org/uk/4.4/_sources/tutorials/performance/using_servers.rst.txt) pueden ser un cuello de botella para las escenas normales. Con unas 200 personas visibles no debería ocurrir, porque el resto son solo datos.

### Arquitectura propuesta

| Pieza | Responsabilidad | Regla |
| --- | --- | --- |
| Núcleo de simulación | Tiempo, economía, NPCs, misiones, reinos | C# puro, 10 pasos por segundo, se ejecuta sin ventana |
| Datos | Objetos, recetas, roles, puestos, biomas | Archivos JSON validados; añadir una receta no toca código |
| Presentación | Mapa, sprites, cámara, sonido | Lee el estado; nunca lo modifica directamente |
| Órdenes | Todo lo que hacen jugador y NPCs | Un único formato: «hacer» y «encargar» comparten código |
| Guardado | Estado completo y versión | Cada versión sabe convertir la anterior |

Esto permite simular 100 días sin pantalla en cada cambio y comprobar si la economía se rompe. También deja abierta la puerta a cambiar de motor, como hizo RimWorld, sin reescribir el juego.

### ¿Aguantarán la CPU el mercado y las estadísticas?

Sí, con mucho margen si se escriben en C#. Hemos medido una versión simplificada de los cálculos en Godot 4.8 y .NET 10, con un solo núcleo de un servidor a 2,1 GHz:

| Actualizar todo el mundo una vez | C# | GDScript |
| --- | --- | --- |
| 80 mercaderes con 200 productos cada uno | 0,17 ms | 3,9 ms |
| 8 estadísticas de 1.500 habitantes | 0,03 ms | 1,5 ms |
| Las dos cosas, con diez veces más mundo | 2,1 ms | 55 ms |

Un fotograma a 60 por segundo dura 16,7 ms, y los precios solo se recalculan una vez al día. Esta carga no obliga a elegir un motor concreto, pero sí justifica C#.

Lo que de verdad consumirá CPU es que muchas personas busquen camino a la vez, y eso no está medido todavía. Por eso solo se simula al detalle a quienes están cerca, las rutas se reparten entre varios fotogramas y la fase 0 incluye una prueba con 200 personajes.

### Presupuesto de rendimiento

60 fotogramas por segundo a 1080p en un portátil con gráfica integrada, 200 personajes en pantalla, 1.500 habitantes simulados, menos de 4 ms por paso de simulación y carga inferior a 10 s.

## Assets

El mayor coste del proyecto es el personaje con todas sus armaduras y armas, así que conviene decidir cómo se produce antes de dibujar nada.

### El personaje por capas

El personaje se compone en capas que comparten la misma animación: cuerpo, armadura y arma o herramienta. Se dibujan 5 direcciones y las otras 3 se obtienen con espejo.

| Animación | Fotogramas | Fase |
| --- | --- | --- |
| Reposo | 4 | 1 |
| Andar | 8 | 1 |
| Talar | 6 | 1 |
| Picar | 6 | 1 |
| Recoger | 4 | 1 |
| Abrir menú o leer el libro | 2 | 1 |
| Atacar | 6 | 2 |
| Bloquear | 2 | 2 |
| Esquivar | 5 | 2 |
| Recibir daño | 2 | 2 |
| Caer | 6 | 2 |

Son 51 fotogramas por dirección y 255 por capa. Con 1 cuerpo, 5 armaduras y 8 armas o herramientas salen 3.570 fotogramas. La fase 1, con cuerpo y una ropa, solo necesita 300.

**Recomendación:** modelos 3D muy simples en Blender, renderizados a píxel con paleta fija y retocados a mano. Cambiar una animación se propaga a todas las armaduras. Hay que probarlo en la fase 0 y comparar con dibujo directo.

### Lista completa

Las cantidades son mínimas y se refieren a piezas distintas, no a fotogramas.

| Categoría | Contenido | Fase 1 | Fase 2 | Fase 3 |
| --- | --- | --- | --- | --- |
| Terreno | 8 superficies con 3 variantes, transiciones, acantilados, agua animada | 1 bioma | 3 biomas | 6 biomas y ruinas |
| Árboles | Por bioma: 3 especies, 3 tamaños, tocón y brote | 3 especies | 9 | 18 |
| Arbustos y plantas | Bayas, hierbas, flores, setas, cultivos en 4 estados | 10 | 20 | 30 |
| Rocas y vetas | Piedra, hierro, carbón, plata, sal; entera y agotada | 4 | 6 | 8 |
| Edificios de asentamiento | Puestos en 3 niveles, casas, hoguera, empalizada | 8 puestos | 16 | 20 |
| Capitales | Castillo, muralla, puertas, mercado, templo | 1 reino | 3 | 6 |
| Construcción | Andamios, solar vacío, puesto vacío, en obras | 4 | 6 | 6 |
| Ruinas | Torres, arcos, estatuas, calzadas, versión «eco» | 5 | 10 | 25 |
| Interiores | Casa, taberna, tienda, taller, templo, salón del trono | 4 | 6 | 10 |
| NPCs | Cuerpos, peinados, ropas y colores combinables; 3 edades | 12 bases | 24 | 40 |
| Retratos de diálogo | Mercaderes, reyes y piezas combinables | 6 | 15 | 30 |
| Fauna | Ciervo, conejo, gallina, oveja, vaca, caballo, pájaros | 6 | 7 | 10 |
| Enemigos | Los diez de la tabla de combate | 0 | 8 | 10 |
| Transporte | Carretilla, carro, caballo montado, barca | 1 | 3 | 4 |
| Armas y asedio | Espada, lanza, hacha, maza, arco; catapulta, ariete | 0 | 7 | 10 |
| Iconos de objetos | Materiales, comida, herramientas, equipo | 60 | 120 | 200 |
| Interfaz | Marcos, botones, cursores, barras, rueda, libro, mapa, tipografía | Completa | Ampliación | Pulido |
| Efectos | Astillas, chispas, polvo, humo, fuego, lluvia, nieve, niebla | 8 | 14 | 20 |
| Estandartes | Escudo editable por el jugador: formas, colores, símbolos | 6 formas | 12 | 20 |
| Música | Tema por reino, viaje, noche, tensión, coronación | 3 temas | 8 | 14 |
| Sonido | Pasos por superficie, herramientas, animales, mercado, interfaz | 60 | 120 | 180 |
| Textos | Diálogos, rumores, misiones, ayudas; preparados para traducir | Español e inglés | Igual | Más idiomas |

### Lo que no estabais contando

Tocones, puestos vacíos, andamios, sombras, transiciones entre terrenos, estados estacionales, iconos, retratos, cursores, tipografía con tildes y eñes, sonido y textos. Suelen sumar más trabajo que los edificios.

**Ahorros.** Las estaciones se hacen cambiando paleta y añadiendo una capa de nieve. Los reinos comparten bases de edificio con tejados, color y adornos propios. Los NPCs se generan combinando piezas.

**Recursos provisionales.** Para las fases 0 y 1 se puede empezar con paquetes de licencia CC0 y sustituirlos después. Cada recurso externo se anota con autor, licencia y enlace desde el primer día.

## Plan de desarrollo

Vuestras tres fases se mantienen y se añade una fase 0 corta para comprobar las apuestas más arriesgadas. Una fase termina cuando cumple sus criterios, no en una fecha: sois dos, y falta saber cuántas horas tenéis para poner un calendario.

### Ser dos y empezar de cero

El GDD describe el juego completo, pero vuestra meta real es la fase 1A: un reino pequeño donde talar, craftear y vender resulte divertido. Todo lo demás se decide cuando eso funcione.

1. **C# básico:** variables, condiciones, bucles, clases y listas. Se practica con un mercado de consola, sin gráficos.
2. **Tutorial oficial «Tu primer juego 2D» de Godot**, cada uno por su cuenta, para que ambos conozcáis el editor.
3. **Git:** una rama por tarea y revisar los cambios del otro antes de unirlos.
4. **Fase 0**, que sirve a la vez de aprendizaje y de prueba.

Reparto sugerido: una persona lleva el mundo visible (mapa, personaje, interfaz) y la otra las reglas (economía, datos, NPCs). El arte empieza con recursos gratuitos. Cambiad de papel en alguna tarea de cada fase, para que ninguno sea imprescindible.

### Fase 0: prototipo

1. Mapa hexagonal de prueba, movimiento, talar y vender.
2. Gesto «hazlo o encárgalo» con un ayudante.
3. Economía de seis reinos sin gráficos, durante 100 días simulados.
4. Un personaje animado con las dos técnicas de producción, y 200 copias caminando a la vez para medir la CPU.

**Se supera si** talar y vender entretiene 10 minutos, el gesto pasa la prueba de los 20 segundos y ningún precio se queda pegado a su límite más de 5 días.

### Fase 1: gestión sin combate

- **1A, un reino:** Valdorna en un mapa de 91 comarcas, con recolección, crafteo, mercado, misiones cercanas y los rangos de campesino y vecino.
- **1B, asentamiento:** fundación, puestos, contratación, salarios y rango de maestre.
- **1C, mundo vivo:** tres reinos (Valdorna con arte propio y otros dos con sus piezas recoloreadas), tres aspirantes, caravanas y libro de mercado completo.

**Se supera si** alguien ajeno al equipo juega 5 horas, funda un campamento sin ayuda y quiere seguir. La partida se guarda y se carga sin perder nada.

**Fuera de esta fase:** combate, derrota, ejércitos, diplomacia y rangos de señor y rey.

### Fase 2: combate y poder

- **2A:** combate personal, fauna hostil, bandidos y modos de derrota.
- **2B:** pelotones, murallas, invasiones y batalla automática.
- **2C:** rangos de señor y rey, diplomacia, leyes, 12 aspirantes y coronación.

**Se supera si** se puede ir de campesino a rey en una partida completa y una invasión perdida deja ganas de recuperarse.

### Fase 3: lore, optimización y refinamiento

Los tres reinos restantes, la Corona Hundida, reliquias, la Lumbre, sucesión familiar, música completa, traducciones, mods, equilibrio y rendimiento.

### Riesgos principales

| Riesgo | Señal de alarma | Respuesta |
| --- | --- | --- |
| Alcance: son tres juegos en uno | La fase 1A no se divierte sola | Recortar reinos y roles antes que verbos |
| Economía inestable | Inflación superior al 3 % cada 5 días | Simulación automática sin pantalla en cada cambio |
| Volumen de arte | Más de un día por animación | Capas, 3D a píxel, menos direcciones |
| La gestión ahoga al RPG | Se pasa más del 60 % del tiempo en paneles | Llevar información al mundo y delegar en el senescal |
| NPCs que parecen tontos | Atascos, ciudades muertas | Pocos comportamientos, visibles y explicados |
| Partidas guardadas rotas | Cambios de datos entre versiones | Versión y conversión desde el primer guardado |

### Primeras diez tareas

- [ ] Fijar versión de Godot y .NET en el repositorio
- [ ] Crear el proyecto de simulación sin dependencias del motor
- [ ] Definir el formato de datos de objetos, recetas y puestos
- [ ] Convertir coordenadas de hexágono a pantalla y al revés, con pruebas
- [ ] Dibujar una comarca de prueba con alturas
- [ ] Mover al personaje con teclado y mando
- [ ] Talar, recoger y guardar en la mochila
- [ ] Mercader con precio, margen y saturación
- [ ] Ayudante y gesto de encargar
- [ ] Guardar y cargar

## Preguntas abiertas y nombre

Nada de esto bloquea la fase 0, pero cada respuesta cambia una parte del documento:

1. **Tiempo.** ¿Cuántas horas a la semana podéis dedicarle cada uno?
2. **Arte.** ¿Alguno de los dos dibuja, o empezamos con recursos gratuitos?
3. **Plataforma.** ¿PC primero y consola después?
4. **Multijugador.** Se ha supuesto un solo jugador. Añadirlo más tarde sería muy costoso.
5. **Vejez y familia.** ¿Queréis herederos, al estilo The Guild? Ahora está en la fase 3.

### Nombre

| Propuesta | Por qué |
| --- | --- |
| **De Barro y Corona** (preferida) | Cuenta el viaje completo en cuatro palabras |
| **Vasallo** | Corto y con conflicto |
| **La Corona Hundida** | Pone el foco en el misterio del centro |
| **Lumbre** | Cálido, une hogar y fe |

Descartamos «Hexarquía», que encajaba con seis reinos y hexágonos, porque ya existe [Hexarchy](https://store.steampowered.com/app/1356810/Hexarchy) en Steam. Los demás necesitan una comprobación de marcas antes de usarse.

## Fuentes

Los datos sobre motores, licencias y controles proceden de las páginas enlazadas en sus tablas, consultadas en diciembre de 2026. Los números de diseño son propuestas propias y están pendientes de prueba.
