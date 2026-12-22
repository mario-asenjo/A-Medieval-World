# Fichas de roles

Las 12 fichas con números exactos. Los mismos datos, en formato que lee el juego, están en [`data/roles.json`](../data/roles.json). Si cambias uno, cambia el otro.

Los valores son un punto de partida equilibrado sobre el papel. Se ajustan jugando.

## Reglas comunes

- Empiezas como campesino. Al llegar a vecino eliges rol, y desde maestre puedes tener un segundo.
- El segundo rol da la mitad de sus ventajas pasivas, redondeando hacia abajo y con un mínimo de 1 en los valores enteros. No da su habilidad ni sus castigos.
- Rey es un cargo: se suma a tus roles y no ocupa hueco.
- Cambiar de rol cuesta 200 monedas y un día en el gremio. Caballero y reliquiero piden 500 la primera vez.
- La habilidad se usa con **F** o con **RB** en el mando.

### Grados

Un rol no tiene experiencia propia. Su grado depende de su estadística principal, así que sube practicando el oficio.

| Grado | Estadística | Puntos totales | Producción como NPC | Salario como NPC |
|---|---|---|---|---|
| Aprendiz | 0 | 0 | ×1 | ×1 |
| Oficial | 25 | 1100 | ×1,1 | ×1,05 |
| Maestro | 50 | 3450 | ×1,25 | ×1,15 |
| Gran maestro | 75 | 7050 | ×1,4 | ×1,25 |
| Leyenda | 100 | 11.900 | ×1,5 | ×1,35 |

Un NPC cuesta al contratarlo cinco días de salario. Las tablas de abajo muestran los cinco grados en ese orden: Aprendiz, Oficial, Maestro, Gran maestro y Leyenda.

### Resumen

| Rol | Grupo | Fase | Rango mínimo | Estadística | Habilidad | Salario al día |
|---|---|---|---|---|---|---|
| [Leñador o minero](#leñador-o-minero) | Económicos | 1 | Vecino | Tala o Minería 10 | Golpe maestro | 12 |
| [Herrero](#herrero) | Económicos | 1 | Vecino | Artesanía 15 | Temple | 25 |
| [Comerciante](#comerciante) | Económicos | 1 | Vecino | Comercio 15 | Regateo | 18 |
| [Guerrero](#guerrero) | Militares | 2 | Vecino | Combate 15 | Grito | 8 |
| [Montero](#montero) | Militares | 1 | Vecino | Supervivencia 15 | Trampa | 14 |
| [Caballero](#caballero) | Militares | 2 | Maestre | Combate 40 | Carga | 30 |
| [Campesino](#campesino) | Sociales | 1 | Campesino | Supervivencia 0 | Echar una mano | 10 |
| [Senescal](#senescal) | Sociales | 1 | Vecino | Liderazgo 15 | Bando | 40 |
| [Rey](#rey) | Sociales | 2 | Rey | Liderazgo 60 | Decreto | No se contrata |
| [Clérigo](#clérigo) | Religiosos | 2 | Vecino | Fe 15 | Bendición | 8 |
| [Boticario](#boticario) | Religiosos | 2 | Vecino | Fe 15 | Cura de campo | 20 |
| [Reliquiero](#reliquiero) | Religiosos | 3 | Maestre | Fe 35 | Eco | 30 |

## Económicos

### Leñador o minero

Saca del bosque o de la roca más que nadie. Al elegir el rol se escoge una rama; cambiarla cuesta como cambiar de rol.

- **Requisitos:** rango de vecino, Tala o Minería a 10. Disponible desde la fase 1.
- **Contrapartida:** sus materias primas saturan antes el mercado: cada venta baja el precio más (0,1 puntos porcentuales por unidad).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Recursos extra de su rama (%) | 25 | 30 | 35 | 40 | 50 |
| Radio en el que ve la calidad de árboles o vetas (celdas) | 8 | 10 | 12 | 14 | 16 |
| *Golpe maestro:* margen para acertar cada marca (s) | 0,25 | 0,27 | 0,3 | 0,32 | 0,35 |
| *Golpe maestro:* unidades extra al acertar las tres (unidades) | 0 | 1 | 1 | 2 | 3 |
| *Golpe maestro:* espera | 20 s | 18 s | 16 s | 14 s | 12 s |

**Golpe maestro** (F mientras talas o picas). Tres marcas de ritmo. Si aciertas las tres, terminas el árbol o la veta en la mitad de tiempo. Si fallas, sigues al ritmo normal. Una vez por árbol o veta. Coste: 15 de aguante.

**Como NPC.** Atiende leñera, mina, cantera o carbonera. En la mina cobra 15 por el riesgo. Salario base: 12 al día. Contratarlo cuesta 60.

- **Puestos:** leñera (12 al día), mina (15 al día), cantera (12 al día), carbonera (10 al día).
- **Objetos:** hacha de piedra, hacha de hierro, hacha de acero, pico de piedra, pico de hierro, pico de acero.
- **Animaciones:** talar, picar, recoger, trabajar en un puesto.
- **Misión de rol:** «El roble del puente». Tala un árbol grande sin fallar el ritmo, o agota tres vetas en un día. Recompensa: 90 monedas.

### Herrero

Convierte mineral en todo lo demás. Es quien más valor añade a cada unidad.

- **Requisitos:** rango de vecino, Artesanía a 15. Disponible desde la fase 1.
- **Contrapartida:** no crea materias primas: sin mineral y carbón no produce.

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Niveles de calidad extra al craftear metal (niveles) | 1 | 1 | 1 | 2 | 2 |
| Probabilidad de no gastar carbón (%) | 0 | 10 | 20 | 30 | 40 |
| Ahorro de material al reparar en una fragua (%) | 100 | 100 | 100 | 100 | 100 |
| *Temple:* anchura de la franja correcta (% de la barra) | 12 | 15 | 18 | 22 | 26 |
| *Temple:* rasgos ofrecidos al acertar (rasgos) | 1 | 1 | 2 | 2 | 3 |

**Temple** (F al terminar la pieza). Al terminar una pieza de metal, detén la barra en la franja al rojo. Si aciertas, se ofrecen uno o más rasgos al azar y eliges uno para la pieza. Un intento por pieza. Fallar no la estropea. Coste: 20 de aguante y 1 carbón.

| Rasgo | Efecto |
|---|---|
| Afilado | +10 % de eficacia |
| Resistente | +30 % de durabilidad |
| Ligero | −15 % de aguante por uso |
| Vistoso | +25 % de valor de venta |
| Certero | +8 % de recurso extra o de golpe crítico |

**Como NPC.** Atiende herrería o taller, equipa a la guarnición y mejora murallas. Salario base: 25 al día. Contratarlo cuesta 125.

- **Puestos:** herrería (25 al día), taller (25 al día).
- **Objetos:** martillo de herrero, lingote de hierro, lingote de acero, carbón.
- **Animaciones:** forjar, trabajar en un puesto.
- **Misión de rol:** «Hierro para la guardia». Entrega tres hachas de hierro de calidad buena o mejor. Recompensa: 260 monedas.

### Comerciante

Gana moviendo lo que otros producen. Vive del libro de mercado y de llegar antes del amanecer.

- **Requisitos:** rango de vecino, Comercio a 15. Disponible desde la fase 1.
- **Contrapartida:** más probabilidad de emboscada en los caminos (50 % más).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Rebaja del margen que se queda el mercader (%) | 50 | 55 | 60 | 65 | 70 |
| Huecos extra de mochila (huecos) | 8 | 8 | 8 | 8 | 8 |
| *Regateo:* unidades con el precio fijo (unidades) | 20 | 24 | 28 | 34 | 40 |
| *Regateo:* réplicas malas señaladas de antemano (réplicas) | 0 | 0 | 1 | 1 | 2 |
| *Regateo:* espera | 1 día | 1 día | 1 día | 1 día | 1 día |

**Regateo** (F en la tienda). Durante el trato, tres réplicas a elegir según el humor del mercader. Si aciertas dos, el precio no se mueve durante un número de unidades. Una vez por día de juego y mercader. Fallar baja 2 de fama en ese reino. Coste: ninguno.

**Como NPC.** Lleva la tienda, el puerto y las caravanas. Salario base: 18 al día. Contratarlo cuesta 90.

- **Puestos:** tienda (18 al día), puerto (18 al día).
- **Objetos:** libro de mercado, mochila de cuero, mochila de viaje.
- **Animaciones:** hablar y regatear, abrir menú o leer, trabajar en un puesto.
- **Misión de rol:** «Sal por lana». Compra en un reino y vende en otro con 100 monedas de beneficio en un mismo día. Recompensa: 200 monedas.

## Militares

### Guerrero

Aguanta en primera línea. Sencillo de llevar y el mejor para aprender a combatir.

- **Requisitos:** rango de vecino, Combate a 15. Disponible desde la fase 2.
- **Contrapartida:** su equipo se desgasta más rápido (20 %).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Daño cuerpo a cuerpo extra (%) | 20 | 22 | 24 | 27 | 30 |
| Ahorro de aguante en golpes y bloqueos (%) | 10 | 12 | 14 | 17 | 20 |
| *Grito:* radio (celdas) | 3 | 3 | 3,5 | 3,5 | 4 |
| *Grito:* duración (s) | 1,5 | 1,7 | 1,9 | 2,2 | 2,5 |
| *Grito:* espera | 30 s | 28 s | 26 s | 23 s | 20 s |

**Grito** (F). Aturde a los enemigos cercanos y corta sus ataques. Los de peligro 5 solo se ralentizan a la mitad. No afecta dos veces al mismo enemigo en 10 s. Coste: 25 de aguante.

**Como NPC.** Miliciano, guardia o escolta de caravana. Salario de paz; en campaña se aplica el coste de su unidad. Salario base: 8 al día. Contratarlo cuesta 40.

- **Puestos:** cuartel (8 al día), torre de vigía (8 al día).
- **Objetos:** espada de hierro, hacha de guerra, maza de hierro, escudo de madera, escudo de hierro, peto de cuero, cota de malla.
- **Animaciones:** atacar, bloquear, esquivar, gritar, recibir daño, caer.
- **Misión de rol:** «El vado». Derrota a cuatro bandidos sin que caiga tu acompañante. Recompensa: 220 monedas.

### Montero

Caza, rastrea y explora. En la fase 1 es el rol de la naturaleza; en la 2 suma arco y emboscada.

- **Requisitos:** rango de vecino, Supervivencia a 15. Disponible desde la fase 1.
- **Contrapartida:** menos daño cuerpo a cuerpo (−20 %).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Carne, cuero y pieles extra (%) | 25 | 30 | 35 | 42 | 50 |
| Radio en el que ve huellas (celdas) | 10 | 12 | 14 | 16 | 18 |
| Comarcas a la redonda cuyo peligro conoce (comarcas) | 1 | 1 | 2 | 2 | 3 |
| *Trampa:* duración sobre enemigos (s) | 3 | 3,5 | 4 | 4,5 | 5 |
| *Trampa:* trampas puestas a la vez (trampas) | 2 | 2 | 3 | 3 | 4 |
| *Trampa:* espera | 8 s | 8 s | 7 s | 7 s | 6 s |

**Trampa** (F). Colocas una trampa que inmoviliza a la primera presa o enemigo que la pise. Las presas pequeñas quedan atrapadas hasta un día. Con cepo de hierro retiene también a osos. Coste: 10 de aguante y 1 trampa de lazo.

**Como NPC.** Caza, revela comarcas vecinas y avisa de invasiones con un día más de margen. Salario base: 14 al día. Contratarlo cuesta 70.

- **Puestos:** cabaña de caza (14 al día), campo de tiro (14 al día).
- **Objetos:** trampa de lazo, cepo de hierro, cuchillo de monte, arco, flecha, mapa de comarca.
- **Animaciones:** colocar trampa u obra, recoger, disparar.
- **Misión de rol:** «Huellas en la nieve». Sigue un rastro de cinco huellas y captura al animal vivo. Recompensa: 110 monedas.

### Caballero

Manda desde la silla. Fuerte en campo abierto y atado a un código de honor.

- **Requisitos:** rango de maestre, Combate a 40 y 500 monedas. Disponible desde la fase 2.
- **Contrapartida:** atacar a civiles o a quien se rinde anula sus ventajas (5 días de juego).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Penalización del terreno que ignora a caballo (%) | 100 | 100 | 100 | 100 | 100 |
| Moral extra de los aliados cercanos (puntos) | 10 | 12 | 14 | 17 | 20 |
| Radio de esa moral (celdas) | 8 | 8 | 9 | 9 | 10 |
| *Carga:* distancia (celdas) | 6 | 6 | 7 | 7 | 8 |
| *Carga:* daño del arma (×) | 2,5 | 2,6 | 2,7 | 2,85 | 3 |
| *Carga:* espera | 25 s | 23 s | 21 s | 18 s | 15 s |

**Carga** (F a caballo). Galope en línea recta que derriba a quien encuentra. Los lanceros en guardia la detienen y te desmontan. Exige 2 celdas libres para coger velocidad. Coste: 40 de aguante.

**Como NPC.** Lidera un pelotón: suma 10 a su moral y permite que actúe sin ti. Salario base: 30 al día. Contratarlo cuesta 150.

- **Objetos:** silla de montar, lanza de hierro, espada de acero, armadura de placas, estandarte.
- **Animaciones:** cabalgar, carga a caballo, atacar, bloquear, señalar o mandar.
- **Misión de rol:** «El juramento». Vence en duelo a un caballero y perdónale la vida. Recompensa: 400 monedas.

## Sociales

### Campesino

El rol inicial. Conoce la tierra y a su gente: vive bien del campo y siempre encuentra trabajo.

- **Requisitos:** rango de campesino, Supervivencia a 0. Disponible desde la fase 1.
- **Contrapartida:** las misiones de nobles pagan menos (−20 %).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Producción extra de los huertos y granjas que atiendes o posees (%) | 20 | 24 | 28 | 33 | 40 |
| Misiones cercanas adicionales en cada tablón (misiones) | 1 | 1 | 2 | 2 | 3 |
| *Echar una mano:* producción del puesto (×) | 2 | 2,1 | 2,2 | 2,35 | 2,5 |

**Echar una mano** (mantener F junto a un puesto). Trabajas en un puesto, tuyo o ajeno, y su producción se multiplica mientras sigues allí. En un puesto ajeno cobras el valor de la mitad de lo añadido. Mínimo 60 s seguidos. No se acumula con Bendición. Coste: ninguno.

**Como NPC.** Atiende cultivos, animales y horno. Salario base: 10 al día. Contratarlo cuesta 50.

- **Puestos:** huerto (10 al día), granja (10 al día), horno (12 al día), establo (10 al día).
- **Objetos:** hoz de hierro, azada de hierro, cubo, ropa de trabajo.
- **Animaciones:** sembrar y segar, trabajar en un puesto, recoger.
- **Misión de rol:** «Pan para todos». Entrega 20 de trigo y 10 panes a la panadera. Recompensa: 80 monedas.

### Senescal

Consigue que las cosas se hagan sin hacerlas. El rol de quien disfruta gestionando.

- **Requisitos:** rango de vecino, Liderazgo a 15. Disponible desde la fase 1.
- **Contrapartida:** trabaja más despacio con sus propias manos (−15 %).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Reducción de salarios (%) | 10 | 11 | 12 | 13 | 15 |
| Encargos en cola a la vez (los demás roles tienen 5) (encargos) | 10 | 14 | 18 | 24 | 30 |
| *Bando:* bandos conocidos (bandos) | 2 | 3 | 4 | 4 | 4 |
| *Bando:* espera | 5 días | 5 días | 4 días | 4 días | 3 días |

**Bando** (F en tu asentamiento). Orden a todo el asentamiento durante un día. Se elige una de las disponibles. Solo uno activo. Exige estar en el asentamiento. Coste: 50 monedas.

| Opción | Efecto |
|---|---|
| Cosecha | +20 % en puestos de comida |
| Obras | +30 % de velocidad de construcción |
| Fiesta | +15 de felicidad, −50 % de producción ese día |
| Vigilia | La guardia ve el doble de lejos y los robos cesan |

**Como NPC.** Gobierna cuando no estás: reasigna trabajadores, compra comida y resuelve peticiones. Sin él, un asentamiento sin dueño presente pierde 2 de felicidad al día. Salario base: 40 al día. Contratarlo cuesta 200.

- **Puestos:** casa del consejo (40 al día), embajada (40 al día), academia (40 al día).
- **Objetos:** contrato de trabajo, cuerno de llamada.
- **Animaciones:** señalar o mandar, abrir menú o leer, hablar y regatear.
- **Misión de rol:** «Cuentas claras». Completa cinco encargos hechos por otras personas en un mismo día. Recompensa: 150 monedas.

### Rey

Es un cargo y no ocupa hueco de rol: al coronarte se suma a los que ya tengas. Un rey herrero sigue siendo herrero.

- **Requisitos:** rango de rey, Liderazgo a 60. Disponible desde la fase 2.
- **Contrapartida:** si te ausentas más de 5 días sin senescal, el reino pierde felicidad. Eres objetivo de asesinos (−5 felicidad al día).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Impuesto máximo sobre los ingresos de tus comarcas (%) | 15 | 16 | 17 | 18 | 20 |
| Tratados activos a la vez (tratados) | 2 | 3 | 3 | 4 | 5 |
| *Decreto:* leyes entre las que puedes elegir (leyes) | 3 | 4 | 5 | 6 | 6 |
| *Decreto:* espera | 10 días | 10 días | 10 días | 10 días | 10 días |

**Decreto** (F en el salón del trono). Una ley para todo el reino. Dura una estación y sustituye a la anterior. Una ley activa por estación (10 días). Coste: 500 monedas.

| Opción | Efecto |
|---|---|
| Mercado franco | Los mercaderes extranjeros traen +30 % de género; impuestos −5 puntos |
| Leva | La milicia no cobra; felicidad −10 |
| Grano real | Nadie pasa hambre: el tesoro paga la comida que falte |
| Caminos | Los caminos dan +15 % de velocidad; 100 monedas al día |
| Perdón | Se borran delitos; fama +10 con el pueblo, −10 con la nobleza |
| Veda | Los recursos se regeneran al doble; producción de leñeras y caza −30 % |

**Como NPC.** No se contrata: se vasalla. Paga el 10 % de sus ingresos y acude con la mitad de su ejército.

- **Objetos:** orden real, tratado, armadura regia, corona antigua.
- **Animaciones:** señalar o mandar, hablar y regatear, abrir menú o leer.
- **Misión de rol:** «La corona». Cumple los requisitos de coronación.

## Religiosos

### Clérigo

Mantiene encendida la Lumbre y unida a la gente. Convierte un asentamiento correcto en uno feliz.

- **Requisitos:** rango de vecino, Fe a 15. Disponible desde la fase 2.
- **Contrapartida:** no puede cobrar misiones religiosas: vive de donativos (5 monedas al día por cada 10 habitantes).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Felicidad extra de tu asentamiento (puntos) | 10 | 11 | 12 | 13 | 15 |
| Reducción de la probabilidad de revuelta (%) | 30 | 35 | 40 | 45 | 50 |
| *Bendición:* producción o daño extra (%) | 25 | 27 | 29 | 32 | 35 |
| *Bendición:* bendiciones activas a la vez (objetivos) | 1 | 1 | 1 | 2 | 2 |
| *Bendición:* espera | 1 día | 1 día | 1 día | 1 día | 1 día |

**Bendición** (F junto al puesto o pelotón). Un puesto o un pelotón rinde más durante un día. En un pelotón suma daño y moral. No se acumula con Echar una mano. Coste: 1 vela y 1 incienso.

**Como NPC.** Atiende la capilla, celebra ritos y media en revueltas. Salario base: 8 al día. Contratarlo cuesta 40.

- **Puestos:** capilla de la Lumbre (8 al día).
- **Objetos:** vela, incienso, incensario, amuleto de la Lumbre.
- **Animaciones:** bendecir y rezar, hablar y regatear.
- **Misión de rol:** «Que no se apague». Lleva una llama encendida entre dos hogueras sin que se apague. Recompensa: 180 monedas.

### Boticario

Cura, previene y viaja a por ingredientes. El mejor compañero de cualquier grupo.

- **Requisitos:** rango de vecino, Fe a 15. Disponible desde la fase 2.
- **Contrapartida:** sus mejores recetas piden plantas de varios reinos.

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Curación extra al comer (%) | 50 | 55 | 60 | 70 | 80 |
| Probabilidad de crear un remedio extra (%) | 20 | 25 | 30 | 40 | 50 |
| *Cura de campo:* vida con la que se levanta (%) | 30 | 35 | 40 | 50 | 60 |
| *Cura de campo:* canalización (s) | 4 | 3,7 | 3,4 | 3 | 2,5 |
| *Cura de campo:* espera | 45 s | 40 s | 36 s | 30 s | 25 s |

**Cura de campo** (mantener F). Levanta a un aliado caído tras una canalización que se interrumpe si te golpean. Si no hay caídos, cura a quien elijas. Un aliado puede ser levantado dos veces por combate. Coste: 20 de aguante y 1 remedio.

**Como NPC.** Atiende la enfermería, reduce a la mitad las bajas permanentes y frena epidemias. Salario base: 20 al día. Contratarlo cuesta 100.

- **Puestos:** enfermería (20 al día).
- **Objetos:** mortero de botica, hierbas, remedio, ungüento, antídoto, tónico de aguante.
- **Animaciones:** curar, recoger, trabajar en un puesto.
- **Misión de rol:** «Fiebre en el molino». Prepara cuatro remedios y llévalos antes del anochecer. Recompensa: 160 monedas.

### Reliquiero

Lee las ruinas. Es el rol de la exploración y la llave de la Corona Hundida.

- **Requisitos:** rango de maestre, Fe a 35 y 500 monedas. Disponible desde la fase 3.
- **Contrapartida:** cada reliquia que llevas te frena y puede atraer a un buscador rival (−5 % de velocidad por reliquia, hasta −20 %; 10 % diario de atraer rival).

| Valor | Aprendiz | Oficial | Maestro | Gran maestro | Leyenda |
|---|---|---|---|---|---|
| Distancia a la que detecta ruinas (comarcas) | 1 | 1 | 2 | 2 | 3 |
| Inscripciones que puede leer (%) | 40 | 55 | 70 | 85 | 100 |
| *Eco:* radio (celdas) | 8 | 9 | 10 | 11 | 12 |
| *Eco:* duración (s) | 8 | 9 | 10 | 12 | 15 |
| *Eco:* espera | 60 s | 55 s | 50 s | 45 s | 40 s |

**Eco** (F entre ruinas). Muestra cómo era el lugar: aparecen puentes, puertas y pasos ocultos que se pueden cruzar mientras dura. Si termina mientras cruzas, vuelves al último suelo firme sin daño. Coste: 20 de aguante.

**Como NPC.** Restaura ruinas de tu reino y atrae peregrinos. Salario base: 30 al día. Contratarlo cuesta 150.

- **Puestos:** casa de reliquias (30 al día).
- **Objetos:** cincel de reliquias, farol, fragmento de inscripción, reliquia menor, reliquia mayor.
- **Animaciones:** eco de las ruinas, abrir menú o leer, recoger.
- **Misión de rol:** «La puerta que ya no está». Cruza un puente desaparecido usando Eco. Recompensa: 350 monedas.

## Cómo se ganan los puntos

La misma tarea da la mitad a partir de 30 repeticiones en un día. Las misiones suman entre 50 y 300 puntos aparte.

| Estadística | Acción | Puntos |
|---|---|---|
| Tala | Talar un árbol pequeño | 3 |
| Tala | Talar un árbol mediano | 4 |
| Tala | Talar un árbol grande | 8 |
| Tala | Plantar un brote | 2 |
| Minería | Agotar una roca | 4 |
| Minería | Agotar una veta de hierro | 6 |
| Minería | Agotar una veta de plata | 12 |
| Artesanía | Craftear | según receta |
| Artesanía | Reparar un objeto | 4 |
| Comercio | Cada 20 monedas de beneficio en una venta | 2 |
| Comercio | Anotar precios de un reino por primera vez en el día | 10 |
| Comercio | Cerrar un regateo | 8 |
| Combate | Vencer a un enemigo, por nivel de peligro | 12 |
| Combate | Bloqueo justo | 2 |
| Combate | Entrenar una hora de juego en el cuartel | 8 |
| Supervivencia | Recolectar una planta | 2 |
| Supervivencia | Cazar una presa pequeña | 6 |
| Supervivencia | Cazar una presa grande | 12 |
| Supervivencia | Segar una celda de cultivo | 3 |
| Supervivencia | Descubrir una comarca | 10 |
| Liderazgo | Encargo cumplido por otro | 3 |
| Liderazgo | Contratar a alguien | 10 |
| Liderazgo | Resolver una petición del asentamiento | 20 |
| Liderazgo | Ganar una batalla al mando | 80 |
| Fe | Rito en una capilla o altar | 6 |
| Fe | Curar a un aliado | 10 |
| Fe | Preparar un remedio | según receta |
| Fe | Restaurar una ruina | 60 |
