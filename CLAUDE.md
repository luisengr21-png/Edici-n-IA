# Canal de YouTube — reglas permanentes de producción

Estas reglas aplican a **todos** los videos que se produzcan en este repositorio: guion, edición, shorts y miniaturas.

> **Reglas vigentes desde el 8.º video (diciembre 2026).**
> El creador pidió videos menos genéricos y con más oficio. Por eso:
> - el guion se escribe para el oído, con gancho específico y sin frases de relleno (sección «Escritura del guion»);
> - la edición es editorial, estilo Vox: recortes, texturas, tipografía y metáforas visuales, con una paleta fija (sección «Estilo de edición»);
> - el personaje principal es diseño del creador; yo hago sus poses y animaciones con ElevenLabs a partir de sus dibujos de referencia;
> - los recursos de Envato (fotos, clips, recortes, texturas y letras) los busco y los descargo yo con el conector;
> - la música y los efectos de Epidemic Sound siguen la estructura del video, con niveles de referencia (sección 2);
> - no se generan imágenes con ElevenLabs, salvo las del personaje;
> - **antes de entregar, el video pasa la «Lista de errores que no se repiten»** (84 observaciones del creador, en dos rondas, en el largo del 8.º video).
>
> Los videos 1 a 7 se hicieron con reglas anteriores (resumidas al final, solo como historial). No se rehacen.

## Idioma: siempre en español
- **Todo lo que le escribo al creador va en español**, sencillo y sin palabras técnicas: respuestas, resúmenes, avisos, preguntas y descripciones de lo que estoy haciendo. Nunca en inglés, ni siquiera una parte. (Pedido del creador, noviembre 2026.)
- También van en español los archivos de entrega, `PENDIENTES.md` y los mensajes de los commits.

## Canal "sin cara" (qué significa exactamente)
- **El creador nunca aparece**: ni su rostro, ni fotos ni videos suyos, ni avatares que lo representen.
- **El personaje principal ilustrado SÍ lleva rostro**, con expresiones según la escena. **Desde el 8.º video el diseño es del creador y las poses las hago yo con ElevenLabs** (ver sección 1, «Personaje»).
- **Rostros en fotos y clips de stock: permitidos.** El creador tiene licencia de todos los recursos que manda, así que se usan completos aunque se vean caras de otras personas. No se recortan ni se le pide cambiarlos por eso. (Decisión del creador, noviembre 2026, en el 4.º video.)
- En `06_recursos.md` ya no hace falta pedir «sin rostro». Solo se describe lo que debe verse.

## Carpetas de entrega: en orden cronológico
- Cada video tiene su carpeta en `entregas/`, con el número del video al inicio para que queden en orden: `01-pobreza-de-lujo`, `02-el-personaje-del-miedo`, `03-no-es-pereza-es-burnout`, `04-la-riqueza-de-otros`…
- **Cada video nuevo toma el siguiente número, con dos dígitos** (`05-…`, `06-…`, `10-…`), para que el orden no se rompa después del 9. Donde estas reglas dicen `entregas/<video>/`, `<video>` es ese nombre con número.

## 1. Recursos: los bajo yo de Envato; el resto lo pone el creador
- **Las fotos, clips, recortes, texturas y letras salen de Envato y los descargo yo** (ver «Envato»). **Las pinturas y lo que no esté en Envato se los pido al creador.** El personaje lo hago yo con ElevenLabs a partir del diseño del creador (ver «Personaje»). Fuera del personaje, nunca genero recursos con IA ni los saco de otro lado.
- **Entregable de la Fase 1: `entregas/<video>/06_recursos.md`.** Es la lista completa de lo que necesito, escena por escena. Para cada recurso indica:
  - escena y tiempo aproximado;
  - qué es, con descripción concreta (ej.: «foto de un perro dormido en un sillón, sin personas», «video de una persona enojada de espaldas golpeando un escritorio»);
  - tipo: `recorte` (PNG sin fondo), `video`, `foto`, `pintura`, `textura` o `personaje`;
  - **nombre exacto del archivo**: `recorte_NNN.png`, `escena_NNN.mp4`, `foto_NNN.jpg`, `personaje_NNN.png`, etc.;
  - la carpeta donde va.
- **Envato (desde el 8.º video, actualizado en diciembre 2026):** yo busco **y descargo** cada recurso con el conector de Envato (`download_stock_item`), sin que el creador tenga que hacer nada.
  - La licencia queda a la cuenta del creador, con el **nombre del video como proyecto** (por ejemplo, «¿Y si te haces rico de golpe?»).
  - **Cada descarga gasta una del creador:** bajo cada recurso una sola vez y reuso el archivo. Antes de descargar, reviso que sea el que encaja (si hace falta, lo veo con `view_items`).
  - Los archivos van a `recursos/<carpeta del video>/` (`RECORTES/`, `FOTOS/`, `VIDEOS/`, `FUENTES/`, `TEXTURAS/`), con el nombre de la lista y `_original` (ej.: `recorte_007_original.jpg`). Los ZIP los descomprimo en su propia carpeta.
  - En `06_recursos.md` y `08_fuentes_y_texturas.md` lo descargado va marcado con ☑ y con el enlace a lo que bajé. Lo que falta va con ☐.
  - Si no hay nada bueno en Envato, dejo la descripción y las palabras clave en inglés para que lo consiga el creador.
- **Lo demás (las pinturas y lo que no hay en Envato) el creador lo sube a una carpeta de Google Drive.** Yo lo descargo a `recursos/` y lo integro en la Fase 2.
- **Si falta algún recurso,** no lo invento ni lo genero con IA. La escena queda con una solución sobria (texto sobre fondo con textura o el recurso de la escena anterior) y lo aviso en `PENDIENTES.md`, para que me lo mande y vuelva a renderizar solo esa escena.
- **Los recursos con licencia no se suben al repositorio** (están en `.gitignore`).

### Personaje principal: diseño del creador, poses con ElevenLabs (desde el 8.º video, actualizado en diciembre 2026)
- **El diseño es del creador:** hombre de pelo negro ondulado y barba corta, sudadera amarilla bajo chamarra negra abierta, jeans grises y tenis negros con suela naranja. Sus dibujos de referencia están en `entregas/08-si-te-haces-rico-de-golpe/personaje_referencia/` (hoja de cuerpo completo, hoja de expresiones y una pose). Si el creador manda un diseño nuevo, se usa ese.
- **Las poses y animaciones las hago yo con ElevenLabs** (pedido del creador, diciembre 2026, en el 8.º video). No lo dibujo con código.
  - **Imágenes fijas:** modelo `gemini-3-pro-image`, con la hoja de cuerpo completo y la de expresiones como referencia. El prompt pide conservar cara, pelo, ropa, colores y el estilo plano con contorno negro, y describe la pose, el gesto y el humor. Fondo blanco liso; yo le quito el fondo con código (PNG sin fondo).
  - **GIF o videos en bucle:** primero una imagen base sobre verde liso (#00FF00) y después la animo con un modelo de video de ElevenLabs. El verde lo quito con código para dejar fondo transparente (`.webm` o `.mov`).
  - **Antes de generar, reviso el costo** con la estimación y se lo digo al creador. Genero una sola vez cada pose y no repito una generación para reintentar sin avisar.
  - Reviso cada resultado: que se parezca al diseño, que no tenga texto, logos ni marcas, y que el fondo salga limpio.
  - Los archivos van a `recursos/<carpeta del video>/PERSONAJE/` (`personaje_NNN_original.png` y `personaje_NNN.png` ya sin fondo).
- En `06_recursos.md` va una sección «Personaje» con cada aparición:
  - el nombre del archivo (`personaje_NNN.png`, o `.webm`/`.mov` con fondo transparente si se mueve);
  - el formato que conviene: **imagen** fija (PNG sin fondo), **GIF o video corto en bucle** (cuando el gesto es el chiste o la emoción) o **secuencia de 2–3 poses** (cuando cambia de emoción en la escena);
  - la **pose** (de cuerpo entero, medio cuerpo, de espaldas, sentado…);
  - el **gesto y la emoción** (se tapa la boca, abraza el boleto, se le cae la quijada, mira de reojo…);
  - qué tiene en las manos o junto a él, y hacia dónde mira (para la composición);
  - el **humor** de la escena, para que se vea más real y no rígido.
- Se pide solo donde suma. Si una idea se explica mejor con un recurso o una metáfora visual, no se usa al personaje.

### Lo que sigo haciendo yo, con código
- **Los textos en pantalla:** palabras clave, cifras, nombres de sección, sellos y notas, con la tipografía y la paleta del video.
- **Los dibujos a mano:** flechas, círculos, subrayados, tachones, X, palomitas y doodles con línea blanca o amarilla.
- **Las gráficas, mapas y líneas de tiempo** en estilo motion graphics.
- **Nada de íconos de emoji** (desde el 8.º video). Un ícono es un doodle propio en SVG o un recorte del creador. Nunca siluetas negras de personajes.
- **Los subtítulos palabra por palabra de los shorts.** En el video largo no hay subtítulos (ver «Estilo de edición»).
- En `06_recursos.md` estas cosas van listadas como «lo hago yo», para que el creador sepa qué va en cada escena sin tener que conseguirlas.
- Sigue vigente la regla de no repetir el mismo texto dos veces en la misma escena.

## 2. Audio: voz, música y efectos de Epidemic Sound
**La música y los efectos van en todos los videos**, en el largo y en los shorts (decisión del creador, diciembre 2026, en el 6.º video). Todo sale de **Epidemic Sound**. Desde el 8.º video se aplica así:

### Música
- **Nada de música «corporativa inspiradora».** Se busca por género, instrumentos y energía concretos (por ejemplo: «piano preparado minimalista, tensión baja» o «contrabajo pizzicato y percusión de madera, juguetón»), nunca por «upbeat».
- **Sigue la estructura del video:**
  - sutil bajo la voz;
  - cambia en los cortes importantes;
  - **el silencio también es un recurso**, sobre todo justo antes de una revelación.
- **Varias pistas a lo largo del video, cada una con su razón.** Prohibido usar la misma pista lo-fi o épica de principio a fin. En el guion técnico se anota qué pista entra, dónde y por qué.
- En los shorts, una sola pista, con la misma regla de búsqueda.
- **Fade in y fade out cortos en cada pista**, para que nada empiece ni termine de golpe.

### Efectos de sonido
- Son lo que más separa un video amateur de uno producido.
- Se usan:
  - texturas que acompañan lo que se ve: papel, lápiz, marcador, cinta adhesiva, tijeras, máquina de escribir, sello de goma;
  - clicks suaves en elementos de interfaz (gráficas, mapas, contadores);
  - ambientes de fondo cuando ayudan (calle, casino, sala de prensa, oficina);
  - efectos propios del tema (caja registradora, tómbola, monedas).
- **Sincronizados con cada animación importante, sin saturar.**
- **Whooshes:** solo sutiles y solo en una transición que de verdad lo justifique.
- **Prohibidos los efectos de manual** pegados a cualquier transición: whooshes por costumbre, risers, boings, vine booms. Tampoco el efecto de brillo (destello) (decisión del creador, diciembre 2026, en el 7.º video), ni firma sonora del canal, salvo que el creador la pida.

### Niveles
- **Voz siempre clara al frente.** Se comprime un poco antes de mezclarla, para que las partes suaves no se pierdan.
- **Ducking:** la música baja sola cuando hay voz y sube un poco en las pausas y en los cortes importantes.
- **Niveles de referencia (desde el 8.º video):**
  - la voz, alrededor de **−14 LUFS integrados** en la mezcla final (pico real −1 dB, medido en el archivo final ya comprimido);
  - la música, **de 18 a 22 dB por debajo de la voz**;
  - los efectos se sienten pero no tapan: el programa (`scripts/dedicas/sonido.py`) los limita a 6 dB por debajo de la voz normal y avisa si algo se pasa.
- **Créditos:** en la descripción, «Música y efectos de sonido: Epidemic Sound». Epidemic Sound está vinculado al canal, sin reclamos de Content ID.
- Las pistas y efectos descargados no se suben al repositorio (`recursos/musica/` y `recursos/sfx/` están en `.gitignore`).

## 3. Imágenes: no generar con ElevenLabs (salvo el personaje)
- **No usar ElevenLabs para generar imágenes** (gasta muchos créditos). ElevenLabs se usa **para la voz y para las poses y animaciones del personaje** (sección 1, «Personaje»). Nada más: ni recursos de stock, ni fondos, ni miniaturas.
- **Miniaturas del video largo:** entregar **10 ideas** en `entregas/<video>/04_miniaturas.md`, en el repositorio de GitHub. Cada idea lleva:
  - el concepto;
  - la composición;
  - el texto (máximo 3–4 palabras);
  - los colores;
  - el título con el que combina;
  - **el prompt listo para copiar**, en inglés, para cualquier generador de imágenes.

  El creador las genera por su cuenta (con otro generador o con Envato). Si después me pasa la imagen, le pongo el texto con código.
- Estilo que le gusta al creador (referencia del video 3: cerillos y pila en llamas):
  - foto conceptual realista de un solo objeto;
  - fondo liso de color fuerte (azul marino);
  - contraste de color (fuego naranja/rojo contra azul);
  - texto enorme y condensado (Anton), en blanco con un acento en rojo vivo;
  - texto centrado en el espacio libre.
- Este estilo es solo para las miniaturas del largo. Las reglas de «Estilo de edición» (paleta, composición asimétrica) son para el video y los shorts.

## 4. Títulos: 10 propuestas con palabras clave
- Entregar **10 títulos** en `05_titulos_y_descripcion.md`, cada uno con la miniatura con la que combina.
- **Jugar con las palabras clave de búsqueda**: incluirlas de forma natural y, cuando ayude, escribir alguna en minúsculas para que destaque o se lea como búsqueda (ej.: «burnout: no es pereza, es agotamiento»).
- El título complementa la miniatura, no repite su texto.

## 5. Descripciones: más alegres, con emojis
- Las descripciones del video largo y de los shorts van con **tono alegre y cercano**, con **emojis**, pero **sin saturar**: unos pocos, donde sumen. (Los emojis se prohíben en pantalla, no en la descripción.)
- Se mantienen los hashtags, los capítulos (en el largo) y las fuentes.

## 6. Shorts: título, descripción y miniatura por cada uno
Para cada short, además del video, entregar:
- **un título** recomendado (máximo 60–70 caracteres, con gancho y palabra clave);
- **una descripción** breve y alegre (1–2 líneas con algún emoji y 3–5 hashtags, incluido #Shorts);
- **una miniatura diseñada** (1080×1920, JPG) en `entregas/<video>/video/short_0N_miniatura.jpg`. Vigente desde el 4.º video (noviembre 2026):
  - no es un simple fotograma: es una portada pensada para atraer clics;
  - lleva el estilo del video (su paleta, su tipografía, sus texturas, sus recortes y el personaje si aplica);
  - un elemento principal fuerte y un texto corto de 2 a 4 palabras, grande y con acento de color;
  - el texto complementa el título del short, no lo repite;
  - composición asimétrica y sin emojis;
  - se arma con código, con los recursos del video (fotos, cuadros de los clips, recortes y textos); no se genera con ElevenLabs.
- **El guion de cada short sigue las mismas reglas de «Escritura del guion»:** gancho específico en la primera frase, sin relleno y pensado para el oído.

El título y la descripción de cada short van en `03_shorts.md`, en la Fase 1, y se confirman en `PENDIENTES.md`, en la Fase 2. La miniatura de cada short se entrega en la Fase 2.
- **Además, siempre en `05_titulos_y_descripcion.md` del mismo video**, en una sección al final llamada «Shorts: título y descripción». Ahí van los 3 shorts con:
  - el nombre del archivo;
  - el título y la descripción, cada uno en su propio bloque listo para copiar.

  Ahí es donde el creador los busca para subirlos. Si cambian en la Fase 2, se actualizan también ahí.

## Narración
- **Siempre la misma voz en todos los videos:** ElevenLabs, voz "BRIAN CM | Young LatAm Spanish Narrator" (`LY1fdYL8QcEDyEkAT4Qq`), modelo `eleven_v4`. No cambiarla salvo que el creador lo pida o grabe su propio audio.
- **Ritmo y emoción (desde el 5.º video):** la narración no debe sonar lineal.
  - **Velocidad variable según lo que pide cada momento:** más rápida en enumeraciones, tensión creciente o momentos divertidos; más lenta en revelaciones, datos fuertes y momentos tristes o reflexivos; pausas antes de los giros.
  - **Emociones que se noten en la voz:** alegría, tensión, tristeza, enojo, sorpresa, ironía o susurro, según la escena.
  - **En el guion:** marcar estas indicaciones en cada frase o párrafo que lo amerite. Se agregan a las de siempre, por ejemplo `[MÁS RÁPIDO]`, `[MÁS LENTO]`, `[ALEGRE]`, `[TENSO]`, `[TRISTE]`, `[ENOJADO]`, `[SORPRENDIDO]`, `[TONO IRÓNICO]` y `[SUSURRO]`.
  - **Al generar la voz:** convertir esas marcas en las etiquetas de audio de `eleven_v4` (por ejemplo `[quickly]`, `[slowly]`, `[excited]`, `[happy]`, `[nervous]`, `[sad]`, `[angry]`, `[surprised]`, `[sarcastic]`, `[whispers]`), consultando antes la guía del modelo.
  - **Generar por bloques cortos** cuando cambie mucho la emoción, para que cada parte tenga su tono.
  - **Revisar al escuchar** que no suene exagerado.

## Escritura del guion (desde el 8.º video)
Reglas del creador, diciembre 2026. Aplican al largo y a los shorts.

### El gancho
- **Específico, nunca genérico.**
  - Genérico es una pregunta o una promesa abstracta.
  - Específico es un dato raro, una escena, una afirmación que contradice lo esperado o un número.
- Antes del gancho no va nada: ni saludo, ni logo animado largo, ni «en este video vamos a ver…».

### Momentos poéticos
- De vez en cuando, frases elegidas con cuidado por cómo suenan, para provocar emoción al escucharlas.
- Pocas y bien puestas, sobre todo en los giros y en el cierre.
- En pantalla, esas frases van con la serif editorial (ver «Tipografía»).

### Estructura y ritmo
- **Prohibida la estructura de tres elementos con ritmo idéntico**: listas como «rápido, fácil y barato» o tres frases paralelas seguidas. Si hay tres cosas, se rompe el ritmo: dos juntas y la tercera aparte, una frase larga y una corta, o se queda en dos.
- **Preguntas al espectador que despierten curiosidad**, no preguntas de relleno.
- **Si hay llamado a suscribirse,** es parte natural de la última idea, nunca la frase de manual.

### Se va a escuchar, no a leer
- **Nada de:**
  - paréntesis, punto y coma ni viñetas en la narración;
  - citas largas;
  - frases que solo funcionen escritas («como se ve arriba», «lo anterior», «el primero… el segundo…»).
- **Números y nombres que se puedan decir con facilidad.** Se redondea cuando ayuda («casi la mitad» en vez de «48.7 %»). Los nombres extranjeros difíciles se dicen una vez y después con un apodo fácil.
- **Frases que se puedan decir de un solo aire.** Sin subordinadas encadenadas.
- **Repetir una palabra clave a propósito está bien**: al oído ayuda a seguir la idea.

### Lista de prohibidos
- **Frases de relleno y aperturas:** «¿Alguna vez te has preguntado…?», «En el mundo actual…», «Hoy en día…», «Hoy vamos a hablar de…», «En este video vamos a ver…», «Sin más preámbulos», «Antes de empezar…», «Imagina un mundo donde…», «Prepárate porque…», «Abróchate el cinturón», «Lo que vas a descubrir te va a volar la cabeza», «Quédate hasta el final».
- **Muletillas de transición:** «Pero eso no es todo», «Y aquí viene lo interesante», «Ahora bien», «Dicho esto», «Cabe mencionar», «Es importante destacar», «En pocas palabras», «Al final del día», «La realidad es que», «Spoiler:».
- **Construcciones gastadas:** «No es solo X, es Y», «No se trata de X, se trata de Y», «Y eso lo cambia todo», «La respuesta te sorprenderá», «Más de lo que crees».
- **Adjetivos y palabras vacías:** «increíble», «revolucionario», «innovador», «poderoso», «fascinante», «impresionante», «transformador», «único», «clave», «sumérgete», «desbloquea», «potencia», «viaje» (como metáfora).
- **Cierres:** «Y eso es todo por hoy», «No olvides suscribirte», «Dale like y suscríbete», «Nos vemos en el próximo video», «Espero que te haya gustado», «Cuéntame en los comentarios qué opinas» (si no hay una pregunta concreta).
- Esta lista no es completa: evito cualquier otra frase de relleno que reconozca.
- **Revisión automática:** `scripts/estilo/revisar_guion.py` busca en el guion las frases prohibidas, los paréntesis, los punto y coma, las viñetas, los porcentajes con decimales y las listas de tres elementos cortos, y se detiene si encuentra algo. Lo corro antes de entregar cada guion.

## Estilo de edición (desde el 8.º video)
Reglas del creador, diciembre 2026. Aplican al video largo y a los shorts. **No aplican a las miniaturas del largo** (sección 3).

### Qué quiere el creador
- **Recortes sin fondo lo más posible**, videos de stock y **motion graphics**, en **estilo Vox**: cada escena con lo necesario para explicar lo que se narra (mapas, líneas de tiempo, gráficas, recortes de periódico resaltados, cámara que recorre un collage).
- **Texturas y tipografía al máximo: es lo que más le importa.** Papel, cartón, grano, fotocopia, tinta, pintura, cinta adhesiva, sellos y recortes de periódico.
- **Metáforas visuales:** no ilustrar literalmente lo que se dice; buscar la imagen que lo signifique. En el guion técnico, cada escena dice cuál es su metáfora cuando la tiene.

### Paleta de colores
| Color | Hex | Uso |
|---|---|---|
| Amarillo | `#f6d208` | acento principal, subrayados, palabra clave |
| Negro | `#111111` | fondo base |
| Blanco | `#ffffff` | texto, contornos de recortes, doodles |
| Gris | `#777777` | elementos secundarios, texturas |
| Naranja | `#e65b25` | alertas, giros, tensión |
| Verde | `#244a3a` | calma, reflexión, fondos alternos |

- **Se pueden agregar colores** para que no se vea monótono (por ejemplo, un tono de papel envejecido o el color propio de una pintura clásica). Se usan con intención, y **en el guion técnico se anota cuándo y por qué entran**.
- **Buen contraste entre texto y fondo siempre** (mínimo WCAG AA).
- **Ya no rige** la regla de «cada escena con un color de fondo distinto»: el negro es la base. Lo que cambia entre escenas es la textura (ver «Fondos»).
- **Si el personaje lleva ropa amarilla o mostaza,** detrás de él no va amarillo ni naranja: van el negro, el verde o el gris.

### Fondos y texturas
- **Siempre una textura**: todas las escenas tienen un fondo con textura (papel negro, cartón, fotocopia, papel envejecido, periódico, pintura, fieltro…), nunca un color plano.
- **Nunca la misma textura en dos escenas seguidas.**
- **Casi nada de grano** (decisión del creador, diciembre 2026: «abusas del grano de película»): una capa fija y casi invisible (opacidad 0.06 como máximo), sin polvo ni rayones encima del video.
- Sobre las texturas muy cargadas va una capa oscura o clara para que el texto se lea.
- Las texturas son paquetes de Envato que busco y descargo yo para cada video (lista en `08_fuentes_y_texturas.md`).
- **Prohibidos:** los degradados morados, los fondos lisos sin textura y los degradados genéricos de «presentación».

### Tipografía
- **2 o 3 familias por video, cada una con su intención.** Por defecto:
  - **condensada gruesa** (Anton) para los impactos: cifras, palabras clave, nombres de sección y sellos;
  - **serif editorial** (DM Serif Display: gruesa y fácil de leer) para los momentos poéticos y las citas;
  - **manuscrita** (Caveat) para las notas y los doodles.
- Se puede cambiar una de las tres por otra letra de Envato si va mejor con el tema; se anota en `08_fuentes_y_texturas.md`.
- **Hespera queda prohibida** (decisión del creador, diciembre 2026), igual que cualquier letra delgada, de fantasía o art déco. La frase se tiene que leer a la primera.
- **Todo texto en pantalla empieza con mayúscula**, sea frase o una sola palabra: notas, etiquetas de gráficas, sellos y datos (decisión del creador, diciembre 2026). Los subtítulos de los shorts siguen la oración: mayúscula solo donde empieza.
- **Prohibidas Inter, Roboto y cualquier sans genérica de sistema.**
- Las letras libres (OFL) están en `public/canal/fonts/`; las de Envato no se suben al repositorio.
- **Notas de papel:** lisas y de color (amarillo post-it, kraft, papel envejecido) para que resalten. Nunca nota blanca sobre fondo claro, ni renglones que no dejen leer lo escrito.

### Composición
- **Composición equilibrada.** Con tres o más elementos, asimétrica y con regla de tercios. **Con uno o dos elementos, van al centro y grandes** (actualizado por el creador, diciembre 2026): nada arrinconado ni medio cuadro vacío «porque sí».
- Nada en el borde: manos, sellos y textos quedan hacia adentro, y el personaje sale completo aunque brinque. Sus animaciones se revisan cuadro por cuadro: si las piernas o la cabeza salen cortadas en el archivo, centrarlo no lo arregla.
- En el guion técnico, cada escena dice dónde va el elemento principal (tercio izquierdo, tercio derecho, abajo…).

### Recortes, fotos y clips
- **Recortes:** PNG sin fondo, con contorno blanco (como calcomanía) y una sombra dura y corta, o ninguna. Se pegan con cinta adhesiva, caen o se deslizan.
- **Fotos y clips:** como recortes de papel con orilla rasgada, como fotocopia o pegados con cinta, con **esquinas rectas**.
- **Prohibidas las tarjetas con esquinas redondeadas y sombra suave.**
- **Pinturas antiguas** como fondo o como recorte, con humor (cosas que no van juntas, puestas juntas para explicar la idea).
- **Tratamientos:** grano, fotocopia, semitono, tinta y papel. Máximo 2 por imagen. El color se ve parejo en toda la imagen: nada de duotono ni de blanco y negro con un acento de color (decisión del creador, noviembre 2026, en el 5.º video).
- **Nada de corazones ni brillos (✨, 🌟, destellos)** junto a las imágenes (decisión del creador, diciembre 2026, en el 7.º video).
- **Prohibido el B-roll genérico de banco** para tapar huecos: manos tecleando, cafés humeantes, drones vacíos. Cada clip tiene que decir algo de la narración.

### Movimiento y cortes
- **Por defecto, corte directo.**
- **Fundidos y whooshes:** solo cuando una animación o un cambio real los justifiquen, nunca por costumbre. En el guion técnico, cada transición que no sea corte lleva su razón.
- **Prohibidas las transiciones llamativas por defecto** (barridos, destellos, giros 3D, glitch).
- Las transiciones justificadas, cuando se usen, van de 0.3 a 0.8 s con suavizado, y nunca la misma dos veces seguidas. Las que van con este estilo: hoja de papel que entra, página que se voltea, recorte que tapa la pantalla, corte en el golpe del sello.
- **Prohibidos los zooms y jump cuts sin motivo.** El movimiento de cámara tiene que seguir algo: un recorrido por el collage, acercarse a un dato, seguir una flecha.
- **Cada elemento entra con una animación que tenga sentido** (se pega con cinta, cae, se escribe, se recorta) y se queda vivo con movimiento mínimo (flotación o parallax suave).
- **Subtítulos:** en el video largo no hay subtítulos cinéticos. Solo palabras clave en pantalla cuando sumen.

### Ritmo
- **Cada escena se arma por capas:** los elementos entran y salen sobre el mismo fondo.
  - **Nunca se ve el fondo solo más de 1 segundo**, ni al empezar la escena ni entre un elemento y otro.
  - Dentro de la escena cambia algo cada 2 a 4 segundos (entra un recorte, cae un sello, se escribe una nota o se mueve la cámara con motivo).
  - El fondo cambia cada 5 a 12 segundos.
- **El ritmo sigue a la voz:** rápido en enumeraciones, datos y momentos irónicos; lento en revelaciones y momentos reflexivos o tristes, con escenas que se arman despacio.

### Personas, empresas y hechos reales (decisión del creador, diciembre 2026)
- **Si la narración nombra a una persona real, se pone su foto real**, la primera vez y cada vez que se le vuelve a mencionar. Nunca un ícono, una credencial gris ni un objeto que la «represente».
- Lo mismo con cosas y hechos reales (el avión presidencial, el ganador disfrazado): se busca la imagen de ese hecho.
- **Empresas y películas muy conocidas** (Apple, Disney, Pixar): logo o imagen reconocible, **menos de 3 segundos** en pantalla.
- La foto se busca en fuentes serias, se revisa que sea esa persona y se anota en `06_recursos.md` (sección «Fotos reales») de dónde salió. Se prefiere Wikimedia Commons u otra licencia libre, con su crédito en la descripción.
- En la entrega se le avisa al creador que las fotos de prensa tienen dueño y que durar menos de 3 segundos ayuda, pero no garantiza que no haya reclamos.

### Derechos
- Fuera de los casos de arriba: nada de logos ni marcas reales, personajes de películas o caricaturas con derechos ni caras de famosos.
- Pinturas solo de dominio público (de autores que murieron hace más de 70 años) o con licencia.

### Lista de errores que no se repiten (84 observaciones del creador, diciembre 2026)
Se revisa **escena por escena, viendo los cuadros**, antes de entregar cualquier video o short.
- **Pantalla vacía:** ningún tramo con solo el fondo.
- **Texto que no aporta:** si la voz ya lo dijo, no se escribe. Solo va en pantalla un dato (cifra, año, nombre, lugar), el título de una sección o una frase para recordar.
- **Imagen que no explica:** lo que se ve tiene que contar exactamente lo que dice la voz. Ejemplo malo: un sobre y un sello de «PELIGRO» para «contrató a alguien para matarlo». Si hay que explicar qué significa el dibujo, se cambia.
- **Elementos simples:** nada de íconos de línea, siluetas, recuadros grises, credenciales o periódicos de mentira con rayas. Se usan fotos, recortes reales o un gráfico elaborado (con escala, detalle y color).
- **Escenas pobres:** un signo de interrogación y una palabra no son una escena. Si faltan elementos, se agregan los que cuenten algo.
- **Encimados:** ningún texto, sello o nota tapa una foto, un recorte, otro texto o la línea de una gráfica. El círculo a mano rodea el dato completo, sin pisarlo.
- **Letras cortadas:** ningún texto pierde la orilla de la última letra (pasaba con la letra manuscrita y con los años). La franja amarilla de los títulos cubre las letras completas, de arriba a abajo.
- **Sellos apagados:** tinta sólida, sobre una placa y grandes. Se leen a la primera.
- **Colores:** la cifra importante lleva un color que resalte, no blanco sobre un fondo cargado. Nada de fondos con manchas detrás de una frase.
- **Los datos van donde les toca:** el saldo va dentro del estado de cuenta, el año aparece cuando se dice y la persona, cuando se le nombra (no tres segundos después).
- **Un mismo estilo por escena:** si la luna es una foto real, el sol también.
- **El instructivo** es una hoja blanca con el título «Instructivo».
- **Fondo que se confunde:** nada de periódico detrás de una foto (menos si es en blanco y negro), ni manchas detrás de letras. Ahí va un fondo liso: papel negro, verde o pizarrón.
- **La X y las marcas de «no»** van en rojo, gruesas y con orilla blanca, para que resalten sobre cualquier imagen.
- **Nada de figuras sueltas sin sentido** (un triángulo para decir «techo»). Si la idea es que algo no tiene límite, se muestra creciendo hasta salir de la pantalla.
- **Mejor una imagen que un texto que repite la voz:** «un pedacito de cada apuesta» es el empleado del casino llevándose fichas.
- **Dos ideas, dos notas:** si hay más de un punto, cada uno va en su propia nota o con su número. Nunca dos frases seguidas en el mismo papel.
- **Objetos reales con detalle:** las monedas llevan relieve; nunca un disco liso.
- **No repetir siempre el mismo recurso:** el boleto rojo es para el boleto ganador. Cuando son muchos boletos, van boletas con números, en varias tintas.
- **Nada de metáforas de cajón que no dicen lo que se narra** (reloj de arena, montaña de papeles).
- **La gente y los lugares se parecen a los de la historia:** si pasa en Chiapas, nada de familias con ropa de invierno ni casas en ruinas. Si alguien deja su hogar, se ve la casa entera, la puerta cerrada y a la gente que se va.

### Revisión automática
- **`python3 scripts/estilo/revisar_escenas.py <plan.json>`** (desde el 8.º video) mide cada escena ya armada y se detiene si hay fondo solo más de 1 s, un texto pegado a la orilla o cortado, un texto encimado, un texto que empieza con minúscula, una letra prohibida, una foto sobre periódico, letras a mano sobre manchas o el personaje fuera de la pantalla. También avisa si un tercio de la pantalla queda vacío o si pasan más de 5 segundos sin que cambie nada. Se corre antes de generar el video, **y además se ven cuadros de todas las escenas**: el programa no juzga si la imagen explica bien la idea.

`scripts/estilo/fase1_editorial.py` genera el guion técnico y la lista de recursos, y se detiene si:
- dos escenas seguidas tienen la misma textura;
- una escena repite un texto o un número;
- aparece un emoji o la palabra «emoji» en lo que va en pantalla;
- una transición que no es corte no trae su razón;
- un color fuera de la paleta no trae su razón.

## Cierre de los videos
- No hacer referencia a otros videos del canal salvo que el creador lo pida en ese video.

## Texto en pantalla
- **Nunca repetir el mismo texto o número dos veces en la misma escena al mismo tiempo.** Por ejemplo:
  - una etiqueta "$0.01" y debajo otra vez "$0.01";
  - un título que repite lo que dice una tarjeta.

  Cada dato aparece una sola vez por escena. Si hace falta reforzarlo, se usa un dibujo, un color o una animación, no el mismo texto. En los shorts, el texto en pantalla tampoco repite lo que ya dicen los subtítulos en ese momento.
- El generador del guion técnico revisa esto automáticamente y se detiene si encuentra textos repetidos en una escena.
- La revisión compara textos completos y también números sueltos (precios, años, porcentajes) entre todos los elementos de una escena.
- El primer video («La trampa de la pobreza de lujo») se hizo antes de esta regla y tiene repeticiones en las escenas 45, 50, 123, 140 y 200–213. Para regenerarlo tal cual, ejecutar `PERMITIR_REPETIDOS=1 python3 scripts/lujo/viz.py`. En los videos nuevos, la regla es obligatoria.

---

## Historial: reglas anteriores (ya no se aplican)
- **Videos 5 a 7 (noviembre y diciembre 2026):**
  - el personaje «Tú» con sudadera mostaza lo dibujaba yo con código (`src/lujo/elements.tsx`, componente `Person`);
  - íconos con emojis de color (Noto Color Emoji);
  - estilo «collage» (prueba aprobada: `src/estilo/PruebaCollage.tsx`; motor `src/collage/Collage.tsx`; generador `scripts/estilo/fase1_collage.py`):
    - fondos de colores distintos en cada escena, con azul marino como máximo en 1 de cada 6;
    - tarjetas con marco blanco y esquinas redondeadas;
    - catálogo variado de transiciones (glitch, zoom, iris, persianas…);
  - audio:
    - la voz +8 dB sobre la música y los efectos;
    - la mezcla normalizada a −12 LUFS.
- **Videos 1 a 3:**
  - **Recursos:**
    - Envato Elements para clips, fotos, gráficos, 3D, fuentes y overlays, propuestos por mí en `06_recursos_envato.md`;
    - respaldo con imágenes generadas con IA (ElevenLabs, `gpt-image-2.5-sunburst`) en `recursos/stock/escena_NNN.jpg`.
  - **Audio:** diseño sonoro completo con Epidemic Sound (varias pistas por sección, stems, EditRecording, ambientes, efectos variados y firma sonora del canal en `recursos/firma/`). Epidemic Sound sigue vinculado al canal, sin reclamos de Content ID.
  - **Miniaturas:** 5 diseños con fondo generado con IA (4 variantes) más texto añadido con código.
