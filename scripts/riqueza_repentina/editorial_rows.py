# Escenas de «¿Y si te haces rico de golpe?» (video 8) en el estilo editorial (CLAUDE.md, desde el 8.º video).
# Formato: ver scripts/estilo/fase1_editorial.py
# Personaje: lo hace el creador. Detrás de él solo texturas negras, verdes o grises (por si lleva ropa amarilla).
# Hilo visual: el marcador del Melate con los 150 millones imaginarios (lo hago yo, como marcador mecánico de estadio).

# Enlaces directos de Envato (se llenan con la búsqueda del conector).
E = {
    'lottery ticket': ('Red color ticket isolated', 'https://elements.envato.com/red-color-ticket-isolated-LFEEU9L'),
    'open hand palm up': ('Close-up of open palm', 'https://elements.envato.com/close-up-of-open-palm-P8GBPH5'),
    'old paper envelope': ('Old envelope isolated on a white', 'https://elements.envato.com/old-envelope-isolated-on-a-white-CSQBWB6'),
    'vintage hourglass': ('Hourglass', 'https://elements.envato.com/hourglass-PV9EBGN'),
    'old trailer home': ('Abandoned Vintage Trailer In Hornitos Ghost Town', 'https://elements.envato.com/abandoned-vintage-trailer-in-hornitos-ghost-town-c-ZKMTRLK'),
    'black masquerade mask': ('Carnival mask isolated, black Venetian disguise', 'https://elements.envato.com/carnival-mask-isolated-on-a-white-background-black-Z536VZF'),
    'lottery ball machine': ('Bingo balls shoot up for selection in slow-motion', 'https://elements.envato.com/bingo-balls-shoot-up-for-selection-in-slow-motion--DTBH54Y'),
    'old instruction manual paper folded': ('Blank white fold brochure isolated', 'https://elements.envato.com/blank-white-fold-brochure-isolated-on-white-backgr-P2V3ELE'),
    'antique balance scale': ('Old balance scale', 'https://elements.envato.com/old-balance-scale-DYNB9TU'),
    'old scroll wax seal': ('Sheet of old parchment paper with wax stamp', 'https://elements.envato.com/sheet-of-old-parchment-paper-with-wax-stamp-isolat-5JR5C8V'),
    'egypt pyramids cutout': ('Frontal view of the Kephren Pyramid in Egypt', 'https://elements.envato.com/frontal-view-of-the-kephren-pyramid-in-egypt-EB3KJZ3'),
    'cave painting bison': ('Cave painting in prehistoric style', 'https://elements.envato.com/cave-painting-in-prehistoric-style-PC6QGZE'),
    'fake nose glasses mustache disguise': ('Funny mask with fake mustache, nose and glasses', 'https://elements.envato.com/funny-mask-with-fake-mustache-nose-and-glasses-iso-7VLJT44'),
    'sweden colorful houses waterfront': ('Small Village On Lake Malaren Near Stockholm', 'https://elements.envato.com/small-village-on-lake-malaren-near-stockholm-in-sw-UPAAEMT'),
    'wooden mouse trap': ('mousetrap isolated on white', 'https://elements.envato.com/mousetrap-isolated-on-white-VY3Q3LG'),
    'casino chips stack': ('Stack of poker chips isolated on white', 'https://elements.envato.com/closeup-shot-of-a-stack-of-poker-chips-isolated-on-M23RDEG'),
    'red dice': ('Six red dices isolated on white', 'https://elements.envato.com/six-red-dices-with-one-to-six-numbers-isolated-on--GJJFEZW'),
    'boardwalk casinos night': ('Steel Pier Ferris wheel glowing over Atlantic Ocean at night', 'https://elements.envato.com/steel-pier-ferris-wheel-glowing-over-atlantic-ocea-TUG74XH'),
    'old wooden door ajar': ('Vintage door with weathered wood isolated', 'https://elements.envato.com/vintage-door-with-frame-and-weathered-wood-texture-P72FC2B'),
    'mansion house cutout': ('Modern classic house with luxury design (3D)', 'https://elements.envato.com/3d-rendering-modern-classic-house-with-luxury-desi-FWD2BNX'),
    'classic car cutout': ('Blue retro car isolated on white', 'https://elements.envato.com/blue-retro-car-isolated-on-white-2FB9S4J'),
    'blackjack dealer hands': ('Blackjack dealer dealing cards in slow motion', 'https://elements.envato.com/blackjack-dealer-dealing-cards-at-casino-table-in--MQH8DFY'),
    'cardboard boxes full of papers': ('Stack of documents and cardboard box isolated', 'https://elements.envato.com/stack-of-documents-and-corrugated-cardboard-box-is-LNKJJ3K'),
    'business handshake': ('Cut out of two male executives shaking hands', 'https://elements.envato.com/cut-out-of-two-male-executives-shaking-hands-E3BK98E'),
    'mexican star pinata': ('Traditional Mexican party piñata on white', 'https://elements.envato.com/traditional-multi-colored-mexican-party-pinata-on--V3YRAFE'),
    'lawyer suit briefcase full body': ('Businessman with leather briefcase on white', 'https://elements.envato.com/businessman-with-stylish-leather-briefcase-on-whit-NEJXLPD'),
    'hand pointing finger': ('Woman pointing with finger isolated on white', 'https://elements.envato.com/partial-view-of-woman-pointing-left-with-finger-is-TKKKGTM'),
    'judge gavel': ('Wooden gavel', 'https://elements.envato.com/wooden-gavel-6BWXJUY'),
    'gold coin front': ('Old empty gold coin isolated', 'https://elements.envato.com/old-empty-gold-coin-on-white-isolated-background-YYAT4BY'),
    'champagne glass': ('Champagne glass isolated on white', 'https://elements.envato.com/champagne-glass-isolated-on-white-background-U3MP8WG'),
    'peacock open tail cutout': ('Male peafowl displaying tail feathers, white background', 'https://elements.envato.com/front-view-of-male-indian-peafowl-displaying-tail--PAN3HXB'),
    'press photographers cameras': ('Photographers trying to make the best shot', 'https://elements.envato.com/photographers-trying-to-make-the-best-shot-9GDCXK3'),
    'open empty briefcase': ('Aluminium briefcase', 'https://elements.envato.com/aluminium-briefcase-PDHKHK9'),
    'smartphone front blank screen': ('Smartphone with blank screen isolated', 'https://elements.envato.com/smartphone-with-blank-screen-isolated-3d-rendering-GD39UW3'),
    'old suitcase vintage': ('Old suitcase', 'https://elements.envato.com/old-suitcase-P87NAHY'),
    'financial advisor suit full body': ('Male executive holding documents (cut out)', 'https://elements.envato.com/cut-out-of-middle-aged-male-executive-holding-docu-Y2L9AUJ'),
    'open safe vault': ('Security metal safe with empty space inside', 'https://elements.envato.com/security-metal-safe-with-empty-space-inside-GL5LGKU'),
    'old mattress cutout': ('Mattress isolated on white', 'https://elements.envato.com/orthopaedic-mattress-isolated-on-white-ERT4J5F'),
    'stock market screens': ('Stock market, trading chart', 'https://elements.envato.com/stock-market-trading-chart-investing-finance-NGEMZ2U'),
    'vintage desk calculator': ('Calculator', 'https://elements.envato.com/calculator-CPZZW73'),
    'potted plant small clay pot': ('Echeveria plant isolated on white', 'https://elements.envato.com/beautiful-echeveria-purpusorum-isolated-on-white-h-3GZ57QA'),
    'vintage desk globe': ('Vintage globe isolated on white', 'https://elements.envato.com/vintage-globe-isolated-on-white-copy-space-9XHXF5C'),
    'monaco harbor': ('Monaco from above', 'https://elements.envato.com/monaco-from-above-SXLE9KB'),
    'vintage beige computer 1980s': ('Old computer monitor, system unit and keyboard', 'https://elements.envato.com/old-computer-monitor-system-unit-keyboard-and-mous-RBTMCEA'),
    'film clapperboard': ('Movie clapper board on white', 'https://elements.envato.com/movie-clapper-board-on-white-background-HS68MRQ'),
    'vintage film reel': ('16mm movie reel, isolated', 'https://elements.envato.com/an-isolated-shot-of-a-16mm-movie-reel-for-projecti-KQP447A'),
    'wooden building blocks': ('Wooden cubes in the form of a pyramid', 'https://elements.envato.com/wooden-cubes-in-the-form-of-a-pyramid-on-an-isolat-LSL4DQR'),
    'full moon cutout': ('Super Moon closeup', 'https://elements.envato.com/super-moon-closeup-QKYYU2R'),
}

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 0 · Gancho: "Dos dólares con cuarenta y seis centavos"')
M('Contrabajo con arco', 'bowed double bass, low suspense, slow pulse, noir', 'el gancho es una historia de suspenso: grave y lento, casi sin melodía')
R('Pensilvania, 1988', 'periódico',
  'Una ficha de archivo se escribe sola. Se pega con cinta el boleto y, del otro lado, el titular del premio.',
  [('recorte', 'Boleto de lotería genérico, sin marca ni logo (si trae marca, la tapo yo)', 'lottery ticket', 'boleto')],
  ['ficha de archivo', 'cinta adhesiva'], [('Pensilvania · 1988', 'nota'), ('$16 MILLONES', 'impacto')],
  comp='boleto en el tercio derecho, un poco girado; ficha y titular en el tercio izquierdo, arriba',
  son=['ambiente de oficina vieja, muy bajo', 'cinta adhesiva al pegar el boleto'], mark='⚡')
R('Ese día, en su cuenta del banco', 'fotocopia',
  'Un estado de cuenta fotocopiado, enorme. Abajo, chiquito, el saldo. Un círculo amarillo lo encierra despacio.',
  [], ['estado de cuenta dibujado', 'círculo amarillo a mano'], [('saldo: $2.46', 'impacto')],
  comp='la hoja ocupa los dos tercios izquierdos; el saldo, diminuto, abajo a la derecha con mucho espacio negativo',
  meta='la cifra diminuta perdida en una hoja enorme: así de poco tenía',
  son=['la música se corta: silencio total', 'un bolígrafo que encierra la cifra'], mark='🪝')
R('Doce meses después, debe un millón', 'papel negro arrugado',
  'Una línea naranja cae en picada hasta debajo de cero. Desde los bordes entran manos abiertas, pidiendo.',
  [('recorte', 'Mano abierta pidiendo, con la palma hacia arriba', 'open hand palm up', 'mano_pide')],
  ['línea que cae (gráfica)'], [('-$1 MILLÓN', 'impacto')],
  comp='la línea cruza de arriba a la izquierda hacia abajo a la derecha; las manos entran por el borde inferior',
  son=['regresa el contrabajo', 'marcador que dibuja la línea', 'papel al entrar cada mano'])
R('y su propio hermano contrató', 'tinta',
  'Penumbra. Un sobre cerrado pasa de una mano a otra. Cae un sello naranja.',
  [('recorte', 'Sobre de carta de papel, cerrado, un poco viejo', 'old paper envelope', 'sobre')],
  ['sello naranja'], [('PELIGRO', 'sello')],
  comp='el sobre se desliza del tercio izquierdo al derecho; el sello cae sobre él, abajo',
  son=['papel que se arrastra', 'golpe seco del sello de goma'])
R('Se llamaba William Post', 'papel envejecido',
  'El nombre en una ficha. Un reloj de arena recortado deja caer su arena. La frase aparece letra por letra.',
  [('recorte', 'Reloj de arena antiguo, de madera y vidrio', 'vintage hourglass', 'reloj')],
  ['ficha de archivo'], [('William «Bud» Post', 'impacto'), ('Ganar le tomó un segundo. Perderlo, apenas un año.', 'poético')],
  comp='frase en el tercio izquierdo con mucho aire alrededor; reloj de arena en el tercio derecho, abajo',
  meta='el reloj de arena: un segundo para ganar, un año para perder',
  color=('papel envejecido', 'es una ficha de archivo y le da a la frase un aire de memoria'),
  entra=('fundido lento desde negro', 'después del susurro viene una pausa larga: la escena tiene que respirar'),
  son=['arena cayendo, muy suave', 'pausa de música antes de la frase'])
R('Y Bud no está solo en esta historia', 'periódico',
  'Recortes de periódico se pegan uno junto al otro: dos boletos iguales y una casa rodante.',
  ['=@boleto', ('recorte', 'Casa rodante vieja (tráiler) de las de parque de casas móviles', 'old trailer home', 'trailer')],
  ['dos recortes de periódico', 'cinta adhesiva'], [('dos veces', 'nota')],
  comp='los recortes se acomodan en diagonal, del tercio izquierdo arriba al tercio derecho abajo',
  son=['tijeras', 'cinta adhesiva'])
R('Y hay un señor que fue a cobrar', 'fotocopia',
  'Un antifaz negro aparece en el hueco donde iría una cara. Una flecha amarilla lo señala.',
  [('recorte', 'Antifaz de carnaval negro, genérico (no de ninguna película)', 'black masquerade mask', 'antifaz')],
  ['silueta de credencial vacía', 'flecha amarilla'], [('disfrazado', 'nota')],
  comp='credencial en el tercio derecho; la palabra a la izquierda, a la altura de la flecha',
  meta='una credencial sin cara: el que gana y no quiere que lo reconozcan',
  son=['lápiz al dibujar la flecha'])
M('Pizzicato juguetón', 'pizzicato strings, marimba, playful, light percussion', 'empieza el juego del Melate imaginario: el tono se vuelve divertido')
R('Ahora pon que el del boleto eres tú', 'video oscuro',
  'Detrás, la tómbola girando, desenfocada. Entra el personaje brincando con su boleto. Aparece el marcador del Melate y cae el sello.',
  [('video', 'Tómbola o máquina de lotería mezclando bolas numeradas, de cerca', 'lottery ball machine', 'tombola'),
   ('personaje', 'Brinca de felicidad abrazando un boleto, la boca abierta de emoción, los pies en el aire. Humor: no lo puede creer.', 'gif', 'feliz')],
  ['marcador mecánico del Melate', 'sello amarillo'], [('¡PREMIO MAYOR!', 'sello'), ('$150 MILLONES', 'impacto')],
  comp='personaje en el tercio izquierdo; marcador arriba a la derecha; sello abajo a la derecha',
  son=['bolas de la tómbola', 'campanita de caja registradora', 'cartelitos del marcador al girar'], mark='⚡')
R('Qué haces primero', 'papel negro',
  'El personaje mira de reojo, pensando, y luego se queda soñando despierto. A su lado, un gafete de trabajo tachado y una casa dibujada a mano que crece de golpe hasta volverse enorme.',
  [('personaje', 'Primero mira de reojo, pensando. Luego junta las manos junto a la mejilla y mira hacia arriba a la izquierda, soñando despierto. Humor: ya se ve viviendo ahí.', 'poses', 'travieso')],
  ['gafete dibujado y tachado', 'casa dibujada a mano que crece de golpe'], [('renunciar', 'nota'), ('¿esta semana?', 'nota')],
  comp='personaje en el tercio derecho; doodles en el tercio izquierdo, uno arriba y otro abajo',
  son=['marcador al tachar', 'lápiz que dibuja rápido'])
R('Lo que sigue es el instructivo', 'cartón',
  'El boleto se voltea y por detrás trae pegado un instructivo doblado, que se despliega.',
  ['=@boleto', ('recorte', 'Instructivo o manual de papel doblado, viejo, sin marcas', 'old instruction manual paper folded', 'instructivo')],
  [], [('el instructivo', 'impacto')],
  comp='boleto y manual en el tercio izquierdo; la palabra en el tercio derecho, abajo',
  color=('kraft del cartón', 'el instructivo llega como si viniera en la caja del premio'),
  son=['papel que se despliega'])
R('Porque ganar es la parte fácil', 'papel negro arrugado',
  'Una balanza antigua: de un lado el boleto, ligerito; del otro, una pesa que la hunde.',
  [('recorte', 'Balanza antigua de dos platos, de metal', 'antique balance scale', 'balanza')],
  ['pesa dibujada'], [('ganar', 'nota'), ('que no se vaya', 'impacto')],
  comp='balanza un poco a la derecha del centro, el plato pesado abajo a la derecha; textos a los lados, a distinta altura',
  meta='la balanza: ganarlo pesa poco, conservarlo pesa mucho',
  son=['metal de la balanza que se inclina'])

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 1 · "Lo que nadie te dice del premio"')
R('Y no hace falta ganarse la lotería', 'papel envejecido',
  'Un testamento con sello de cera se desdobla solo.',
  [('recorte', 'Testamento antiguo: pergamino con sello de cera roja', 'old scroll wax seal', 'testamento')],
  [], [('la herencia del tío', 'nota')],
  comp='testamento en el tercio izquierdo, inclinado; nota en el tercio derecho, arriba',
  color=('papel envejecido', 'es un documento de familia, viejo'),
  son=['papel que se desdobla', 'cera que cruje'])
R('Y al que tenía un terreno', 'fotocopia',
  'Foto aérea de un terreno baldío. Una línea amarilla se dibuja como carretera y pasa justo por en medio.',
  [('foto', 'Terreno baldío visto desde arriba, con tierra y algo de hierba, sin casas', 'aerial empty land plot')],
  ['carretera dibujada en amarillo'], [('el terreno que nadie quería', 'nota')],
  comp='la foto ocupa los dos tercios de la derecha; la nota a la izquierda, abajo',
  meta='la carretera que «toca» el terreno y lo vuelve oro',
  son=['marcador que dibuja la carretera', 'auto que pasa, lejos'])
R('Pero empecemos por la lotería', 'pizarrón verde',
  'En gis: muchísimas bolitas grises y, en medio de todas, una sola amarilla.',
  [], ['bolitas en gis', 'una bolita amarilla'], [('1 entre 32 millones', 'impacto')],
  comp='la bolita amarilla en el punto de tercios de arriba a la derecha; la cifra abajo a la izquierda',
  meta='la bolita amarilla perdida entre millones',
  son=['gis sobre el pizarrón'], mark='⚡')
R('Si jugaras tres veces por semana', 'papel negro',
  'Una línea de tiempo que corre hacia atrás: pasa por las pirámides, por las pinturas de las cavernas y sigue de largo.',
  [('recorte', 'Pirámides de Egipto recortadas, sin cielo', 'egypt pyramids cutout'),
   ('recorte', 'Pintura rupestre de animales (bisonte o caballo) en piedra', 'cave painting bison')],
  ['línea de tiempo dibujada'], [('200 mil años', 'impacto'), ('ve apartando la fecha', 'nota')],
  comp='la línea cruza de derecha a izquierda; los recortes se quedan atrás, abajo; la cifra aparece al final, a la izquierda',
  meta='la espera es más larga que toda la historia que conocemos',
  son=['clicks suaves en cada marca de la línea'])
R('Y en Estados Unidos está peor', 'fotocopia',
  'Mapa de Estados Unidos hecho con puntitos de semitono. Uno solo se pinta de amarillo.',
  [], ['mapa en semitono'], [('casi 300 millones', 'impacto')],
  comp='mapa en los dos tercios de la izquierda; la cifra a la derecha, arriba',
  son=['click al encenderse el punto amarillo'])
M('Piano preparado', 'prepared piano, minimal, low tension, sparse', 'el síndrome de la riqueza repentina es incómodo: notas sueltas, sin ritmo alegre')
R('Ahora supón que, contra todo, te tocó', 'papel verde',
  'El personaje sentado sobre una montaña de billetes, con una sonrisa nerviosa.',
  [('personaje', 'Sentado encima de una montaña de billetes, con una sonrisa forzada y nerviosa, una gota de sudor. Humor: debería estar feliz y no sabe por qué no lo está.', 'imagen', 'nervioso')],
  [], [('en la gloria', 'nota')],
  comp='personaje en el tercio derecho; nota en el tercio izquierdo con mucho espacio negativo',
  son=['billetes que se acomodan'])
R('Pues a mucha gente le pasa lo contrario', 'tinta',
  'Una etiqueta de expediente médico se llena sola con el nombre del síndrome.',
  [], ['etiqueta de expediente'], [('síndrome de la riqueza repentina', 'impacto')],
  comp='la etiqueta en el tercio izquierdo, inclinada, con espacio negativo a la derecha',
  son=['máquina de escribir al llenar la etiqueta'])
R('Lo describieron dos psicólogos', 'fotocopia',
  'Una foto de oficina de los años noventa, pegada con cinta. Un mapa chiquito de California.',
  [('foto', 'Oficina de una empresa de computadoras de los años 90, con gente joven trabajando en monitores viejos', '1990s office computers people')],
  ['mapa de California en línea blanca'], [('California, finales de los 90', 'nota')],
  comp='foto en los dos tercios de la derecha; mapa y nota a la izquierda, abajo',
  son=['cinta adhesiva', 'ambiente de oficina con teclados viejos, bajo'])
R('Primero llega la ansiedad', 'papel negro arrugado',
  'El personaje abraza una caja fuerte y mira por encima del hombro. Alrededor se dibujan ojos que lo miran.',
  [('personaje', 'Abraza una caja fuerte con fuerza y mira hacia atrás por encima del hombro, desconfiado, con los ojos muy abiertos. Humor: paranoia exagerada.', 'gif', 'desconfiado')],
  ['ojos dibujados alrededor'], [('ansiedad', 'nota'), ('desconfianza', 'nota')],
  comp='personaje en el tercio izquierdo; los ojos lo rodean desde la derecha; textos a la derecha, a distinta altura',
  son=['lápiz que dibuja los ojos, uno por uno'])
R('Y lo más raro de todo es la culpa', 'papel negro',
  'Unos lentes con nariz y bigote falsos, de disfraz. Encima, la palabra culpa.',
  [('recorte', 'Lentes de disfraz con nariz y bigote falsos (de juguete, genéricos)', 'fake nose glasses mustache disguise')],
  [], [('culpa', 'impacto'), ('el impostor, con muchos ceros', 'nota')],
  comp='los lentes en el tercio derecho; culpa en naranja a la izquierda, arriba',
  meta='el disfraz del impostor: sentir que ese dinero no es tuyo',
  son=['un pop suave de juguete al aparecer los lentes'])
R('Seguro has oído que siete de cada diez', 'periódico',
  'Un titular de periódico recortado con el famoso dato. Cae encima un sello naranja.',
  [], ['titular de periódico dibujado', 'sello naranja'], [('7 de cada 10 ganadores quiebran', 'impacto'), ('MITO', 'sello')],
  comp='titular en el tercio superior, cargado a la izquierda; sello abajo a la derecha, girado',
  son=['periódico que se dobla', 'golpe del sello'], mark='🪝')
R('El peligro, eso sí, es real', 'fotocopia',
  'Mapa de Florida en línea blanca, lleno de puntitos: cada uno es un ganador.',
  [], ['mapa de Florida en semitono'], [('35 mil ganadores', 'nota')],
  comp='mapa en el tercio derecho; la nota a la izquierda, arriba',
  son=['clicks muy suaves mientras aparecen los puntos'])
R('Los de premios grandes no se salvaron', 'papel negro',
  'Gráfica dibujada: dos líneas, la de premios chicos y la de premios grandes. La grande tarda más, pero llega al mismo lugar.',
  [], ['gráfica de dos líneas'], [('bancarrota', 'impacto'), ('solo la retrasaron', 'nota')],
  comp='gráfica en los dos tercios de la derecha; textos a la izquierda',
  son=['marcador que dibuja cada línea'])
R('La buena noticia viene de Suecia', 'papel verde',
  'Foto de casas de colores junto al agua, en Suecia. El verde entra como respiro.',
  [('foto', 'Casas de colores junto al agua en un pueblo de Suecia, día soleado', 'sweden colorful houses waterfront')],
  [], [('más contentos', 'nota')],
  comp='foto en el tercio derecho, como recorte con orilla rasgada; nota a la izquierda, abajo',
  son=['ambiente suave de agua y gaviotas'])
R('O sea que el dinero sí ayuda', 'papel negro arrugado',
  'Una trampa para ratones de madera, con un billete de carnada.',
  [('recorte', 'Trampa para ratones de madera, de las clásicas', 'wooden mouse trap', 'trampa')],
  ['billete dibujado'], [('el dinero sí ayuda', 'nota')],
  comp='la trampa abajo a la derecha; la nota arriba a la izquierda',
  meta='la trampa con el billete de carnada: lo que te ayuda también te puede atrapar',
  son=['resorte de la trampa, tenso, sin soltarse'])
R('Así que vamos a jugar', 'papel negro',
  'El marcador del Melate crece hasta llenar el tercio derecho. Los números giran.',
  [], ['marcador mecánico del Melate'], [('$150 MILLONES', 'impacto'), ('¿qué tan rápido se van?', 'nota')],
  comp='marcador en el tercio derecho; la pregunta abajo a la izquierda',
  son=['cartelitos del marcador al girar'])

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 2 · Trampa 1: "La mesa de juego"')
M('Jazz de club', 'smoky jazz club, upright bass, brushed drums, mid tempo', 'entramos al casino: suena a sala de juego de noche')
R('La primera trampa suena absurda', 'fieltro verde',
  'Sobre el fieltro caen fichas y dos dados. El nombre de la trampa se pega como cinta.',
  [('recorte', 'Fichas de casino apiladas, sin logos', 'casino chips stack', 'fichas'),
   ('recorte', 'Dos dados rojos', 'red dice', 'dados')],
  [], [('TRAMPA 1: APOSTAR', 'impacto')],
  comp='fichas y dados abajo a la izquierda; el nombre arriba a la derecha',
  entra=('hoja de papel que entra', 'abre la primera trampa, como un capítulo nuevo'),
  son=['fichas que caen sobre el fieltro', 'dados que ruedan'], mark='⚡')
R('Pues tiene su lógica', 'papel negro arrugado',
  'Un calendario dibujado: en cada semana se pega un boleto viejo.',
  ['=@boleto'], ['calendario dibujado'], [('cada semana', 'nota')],
  comp='calendario en el tercio derecho; la nota a la izquierda, abajo',
  son=['cinta adhesiva, una vez por semana'])
R('Y ganar no le quita lo apostador', 'tinta',
  'El boleto se dobla y se convierte en un dado.',
  ['=@boleto', '=@dados'], [], [('la suerte está de su lado', 'nota')],
  comp='la transformación pasa en el tercio izquierdo; la nota a la derecha',
  meta='el boleto que se vuelve dado: el que gana sigue apostando',
  son=['papel que se dobla', 'dado que cae'])
R('Si no, pregúntale a Evelyn Adams', 'periódico',
  'Una ficha de archivo con su nombre y el boleto pegado.',
  ['=@boleto'], ['ficha de archivo'], [('Evelyn Adams', 'impacto'), ('Nueva Jersey · 1985', 'nota')],
  comp='ficha en el tercio izquierdo; boleto en el derecho, más abajo',
  son=['cinta adhesiva'])
R('y al año siguiente se la volvió a ganar', 'fotocopia',
  'Un segundo boleto cae encima del primero. Sello amarillo.',
  ['=@boleto'], ['sello amarillo'], [('OTRA VEZ', 'sello'), ('1986', 'nota'), ('+5 millones de dólares', 'impacto')],
  comp='boletos encimados en el tercio derecho; textos escalonados a la izquierda',
  son=['golpe del sello'])
R('Pero le encantaba apostar', 'video oscuro',
  'Detrás, un malecón con casinos iluminados de noche, desenfocado. Al final se pega la casa rodante.',
  [('video', 'Malecón o paseo frente al mar con edificios de casinos iluminados de noche, sin letreros legibles', 'boardwalk casinos night'), '=@trailer'],
  [], [],
  comp='la casa rodante entra en el tercio izquierdo, abajo, chiquita frente a las luces',
  meta='las luces del casino contra la casa rodante: de dónde a dónde',
  son=['ambiente de casino a lo lejos'])
R('La suerte le tocó la puerta dos veces', 'papel envejecido',
  'Una puerta vieja entreabierta. La frase aparece despacio, en serif.',
  [('recorte', 'Puerta vieja de madera, entreabierta', 'old wooden door ajar')],
  [], [('La suerte le tocó la puerta dos veces.', 'poético')],
  comp='puerta en el tercio derecho; la frase a la izquierda, con mucho espacio negativo',
  color=('papel envejecido', 'es un momento poético y el tono cálido lo hace sentir como recuerdo'),
  son=['dos toques en una puerta de madera', 'la música baja casi al silencio'])
R('Y el casino tiene algo muy peligroso', 'fieltro verde',
  'Se dibuja un techo sobre las fichas. Las fichas crecen, rompen el techo y se salen del cuadro.',
  ['=@fichas'], ['techo dibujado que se rompe'], [('no tiene techo', 'impacto')],
  comp='la pila sube por el tercio izquierdo hasta salirse por arriba; el texto a la derecha',
  meta='un techo que no aguanta: en el casino no hay límite',
  son=['fichas que se apilan, cada vez más rápido'])
R('Una casa lleva meses de trámites', 'cartón',
  'Una casa y un coche recortados, cada uno con una etiqueta de papeleo.',
  [('recorte', 'Casa grande y elegante (mansión), de frente', 'mansion house cutout', 'mansion'),
   ('recorte', 'Coche clásico de colección, sin logos visibles', 'classic car cutout', 'auto')],
  ['etiquetas de papeleo'], [('trámites', 'nota'), ('se revende', 'nota')],
  comp='casa en el tercio izquierdo, coche en el derecho, a distinta altura',
  color=('kraft del cartón', 'es el papeleo de las compras grandes, como una caja de archivo'),
  son=['sello de goma pequeño en cada etiqueta'])
R('En la mesa de blackjack, en cambio', 'video oscuro',
  'Detrás, las manos de un crupier reparten cartas. Una flecha amarilla señala la orilla de la mesa.',
  [('video', 'Crupier repartiendo cartas en una mesa de blackjack, solo se ven las manos', 'blackjack dealer hands')],
  ['flecha amarilla'], [('un pedacito de cada apuesta', 'nota')],
  comp='la nota en el tercio izquierdo, arriba; la flecha baja hacia las manos',
  son=['cartas que se reparten'])
R('Con apuestas de medio millón de dólares', 'pizarrón verde',
  'La cuenta se hace en gis. El resultado se subraya en amarillo.',
  [], ['cuenta en gis', 'subrayado amarillo'], [('medio millón por mano', 'nota'), ('+2 millones de pesos cada hora', 'impacto')],
  comp='cuenta en el tercio izquierdo; resultado abajo a la derecha',
  son=['gis', 'caja registradora'])
R('Y como ya eres cliente especial', 'pintura',
  'Una pintura de un salón de palacio. Una cuerda de terciopelo se abre sola.',
  [('pintura', 'Salón de palacio lujoso, pintura antigua de dominio público (por ejemplo, interiores de Versalles o un salón barroco)', 'palace interior painting baroque')],
  ['cuerda de terciopelo dibujada'], [('SIN LÍMITE', 'sello')],
  comp='la cuerda se abre en el tercio izquierdo; el sello cae a la derecha',
  meta='la sala privada como un palacio: te tratan como rey mientras te vacían',
  color=('los dorados de la pintura', 'la sala privada es puro lujo'),
  son=['puerta pesada que se abre', 'murmullo de sala'])
R('Marcador: si te quedaste en el casino', 'papel negro',
  'El marcador del Melate gira a toda velocidad hasta quedar en ceros.',
  [], ['marcador mecánico del Melate'], [('$0', 'impacto')],
  comp='marcador en el tercio derecho; la cifra final se enciende en naranja',
  son=['cartelitos del marcador girando rápido', 'un último clac'])
M('Teclados vintage', 'vintage analog synth arpeggio, curious, mid tempo, no drums', 'Mandel le gana al sistema con matemáticas: suena a cálculo')
R('¿Y nadie le ha ganado nunca al sistema?', 'tinta',
  'Un signo de interrogación gigante se dibuja a mano.',
  [], ['signo de interrogación dibujado'], [('¿nadie?', 'nota')],
  comp='el signo en el tercio derecho; la nota pequeña a la izquierda, abajo',
  son=['marcador grueso'])
R('Mandel hizo una cuenta muy sencilla', 'pizarrón verde',
  'En gis: todas las combinaciones, una caja que las encierra y una palomita amarilla.',
  [], ['cuenta en gis', 'palomita amarilla'], [('Stefan Mandel', 'impacto'), ('todas las combinaciones', 'nota')],
  comp='nombre arriba a la izquierda; cuenta en el centro-derecha; palomita abajo a la derecha',
  son=['gis', 'palomita'])
R('En 1992 lo intentó en Virginia', 'fotocopia',
  'Mapa de Virginia en línea blanca. Cajas llenas de boletos y una impresora vieja.',
  [('recorte', 'Cajas de cartón abiertas llenas de papeles o boletos', 'cardboard boxes full of papers', 'cajas'),
   ('recorte', 'Impresora vieja de matriz de puntos, de los años 80 o 90', 'dot matrix printer vintage')],
  ['mapa de Virginia'], [('1992', 'nota'), ('$27 millones de dólares', 'impacto')],
  comp='mapa en el tercio derecho; impresora y cajas abajo a la izquierda',
  son=['impresora de matriz de puntos', 'cajas que se apilan'])
R('En su vida, Mandel ganó la lotería catorce veces', 'cartón',
  'Catorce boletos se pegan uno tras otro con cinta. Al final cae un sello.',
  ['=@boleto'], ['sello naranja'], [('14 veces', 'impacto'), ('REGLAS NUEVAS', 'sello')],
  comp='los boletos forman una fila en diagonal; la cifra en el tercio izquierdo, arriba',
  color=('kraft del cartón', 'son las cajas donde Mandel guardaba los boletos'),
  son=['cinta adhesiva, rápido, una vez por boleto', 'golpe del sello'])
R('Pero tú no eres Mandel', 'papel verde',
  'El personaje con un dado en la mano, dudando si tirarlo.',
  [('personaje', 'De pie, sostiene un dado frente a su cara y lo mira con duda, una ceja levantada. Humor: la tentación.', 'imagen', 'dado')],
  [], [('a la suerte no se le pide dos veces', 'nota')],
  comp='personaje en el tercio izquierdo; frase a la derecha, abajo',
  son=['la música se va apagando'])

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 3 · Trampa 2: "La fila afuera de tu casa"')
M('Pizzicato y fagot', 'pizzicato strings and bassoon, clumsy comedic, mid tempo', 'la fila de gente pidiendo dinero es la parte cómica')
R('La segunda trampa llega sola', 'pintura',
  'La pintura del abogado del pueblo, con la gente haciendo fila. El nombre de la trampa se pega encima.',
  [('pintura', '«El abogado del pueblo» de Pieter Brueghel el Joven (hacia 1620): un abogado en su despacho lleno de papeles, con campesinos haciendo fila', 'Pieter Brueghel village lawyer', 'abogado_pintura')],
  [], [('TRAMPA 2: LA FILA', 'impacto')],
  comp='el nombre en el tercio de arriba, cargado a la derecha, sin tapar la fila',
  meta='una pintura de hace 400 años con la misma fila de siempre',
  color=('los ocres de la pintura', 'es un cuadro antiguo y su color se respeta'),
  entra=('página que se voltea', 'abre la segunda trampa'),
  son=['murmullo de gente'], mark='⚡')
R('Ahí está el compadre', 'papel negro arrugado',
  'El personaje se asoma por una puerta entreabierta. Afuera, la fila: un apretón de manos y una piñata.',
  [('personaje', 'Se asoma con miedo por una puerta entreabierta, solo se ve medio cuerpo, los ojos muy abiertos. Humor: «¿y ahora quién es?».', 'imagen', 'asomado'),
   ('recorte', 'Dos manos con traje dándose un apretón (cerrar un trato)', 'business handshake', 'trato'),
   ('recorte', 'Piñata mexicana de colores', 'mexican star pinata')],
  [], [('el compadre', 'nota'), ('la tía de las posadas', 'nota')],
  comp='personaje en el tercio izquierdo; la fila se forma hacia la derecha',
  son=['timbre de casa', 'papel al entrar cada recorte'])
R('Y hasta atrás, muy pacientes', 'fotocopia',
  'Al final de la fila, un abogado con portafolio mira su reloj.',
  [('recorte', 'Abogado de traje con portafolio, de cuerpo entero', 'lawyer suit briefcase full body', 'abogado')],
  [], [('los abogados', 'impacto')],
  comp='abogado en el tercio derecho, al fondo; el texto en el izquierdo',
  son=['tic tac de reloj'])
R('Porque cuando tienes mucho dinero', 'tinta',
  'Una diana dibujada. Varias manos señalando entran desde los bordes.',
  [('recorte', 'Mano señalando con el dedo índice', 'hand pointing finger', 'dedo')],
  ['diana dibujada'], [('un blanco', 'impacto'), ('tus ex', 'nota')],
  comp='diana en el tercio derecho; las manos entran desde la izquierda y desde abajo',
  son=['marcador que dibuja la diana'])
M('Contrabajo con arco (la del inicio)', 'bowed double bass, low suspense, slow pulse, noir', 'regresa Bud Post: la misma pista del gancho lo conecta con el principio')
R('¿Te acuerdas de Bud Post', 'papel envejecido',
  'Regresa la ficha del inicio, con el boleto.',
  ['=@boleto'], ['ficha de archivo del inicio'], [('Bud Post, otra vez', 'nota')],
  comp='ficha en el tercio izquierdo, igual que al inicio',
  color=('papel envejecido', 'es la misma ficha de archivo del principio'),
  son=['papel'])
R('Una exnovia lo demandó', 'periódico',
  'Cae un mazo de juez. Una lista se escribe a mano.',
  [('recorte', 'Mazo de juez de madera', 'judge gavel', 'mazo')],
  ['lista a mano'], [('demanda', 'nota'), ('negocios que tronaron', 'nota')],
  comp='mazo en el tercio derecho, abajo; lista a la izquierda',
  son=['golpe del mazo', 'lápiz'])
R('Y su hermano contrató al asesino', 'tinta',
  'Regresa el sobre del inicio, ahora encima del testamento.',
  ['=@sobre', '=@testamento'], [], [('la herencia', 'nota')],
  comp='sobre y testamento en el tercio izquierdo; la nota a la derecha, arriba',
  son=['papel que se arrastra, despacio'])
R('El plan falló', 'papel negro',
  'Una palomita amarilla. Luego unos billetes dibujados salen volando por la derecha. La frase en serif.',
  [], ['palomita amarilla', 'billetes dibujados que se van'], [('Bud se salvó. Su dinero, no.', 'poético')],
  comp='la frase en el tercio izquierdo; los billetes se van por el borde derecho',
  son=['silencio', 'hojas al viento, muy suave'])
M('Pizzicato y fagot (regresa)', 'pizzicato strings and bassoon, clumsy comedic, mid tempo', 'regresa el tono irónico de la fila')
R('Claro, tú puedes pagar a los mejores abogados', 'papel verde',
  'El personaje, presumido, junto al abogado. Un taxímetro dibujado corre.',
  [('personaje', 'Con lentes oscuros y los brazos cruzados, muy seguro de sí mismo, sonrisa de lado. Humor: se siente intocable.', 'imagen', 'presumido'), '=@abogado'],
  ['taxímetro dibujado'], [('$2,500 dólares la hora', 'impacto')],
  comp='personaje en el tercio izquierdo, abogado detrás; cifra arriba a la derecha',
  son=['clicks del taxímetro', 'caja registradora'])
R('Y en un pleito largo', 'fotocopia',
  'Dos barras: la de los abogados crece más que la de la demanda. Una X naranja.',
  [], ['dos barras', 'X naranja'], [('abogados', 'nota'), ('la demanda', 'nota')],
  comp='barras en el tercio derecho; la X sobre la más alta',
  son=['marcador', 'la X al tacharse'])

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 4 · Trampa 3: "Presumir"')
R('La tercera trampa es la primera', 'pintura',
  'La pintura del hijo pródigo derrochando su herencia. El nombre de la trampa encima.',
  [('pintura', '«El hijo pródigo» de Jan Sanders van Hemessen (1536): el hijo de fiesta en una taberna, gastándose la herencia', 'Jan van Hemessen prodigal son painting')],
  [], [('TRAMPA 3: PRESUMIR', 'impacto')],
  comp='el nombre abajo a la izquierda, sin tapar la escena de la taberna',
  color=('los rojos y dorados de la pintura', 'es la fiesta del que derrocha'),
  entra=('hoja de papel que entra', 'abre la tercera trampa'),
  son=['risas de taberna, lejos'], mark='⚡')
R('Porque, aunque suene a chiste', 'cartón',
  'La casa y el coche regresan con flechas amarillas que suben.',
  ['=@mansion', '=@auto'], ['flechas amarillas que suben'], [('vale más', 'nota')],
  comp='casa a la izquierda, coche a la derecha; las flechas suben por el tercio derecho',
  color=('kraft del cartón', 'regresan las compras grandes de la trampa 1'),
  son=['clicks en cada flecha'])
R('Los millonarios hasta se quejan', 'papel negro arrugado',
  'Una moneda dorada atrae a otras como imán.',
  [('recorte', 'Moneda dorada, de frente, sin logos ni símbolos', 'gold coin front', 'moneda')],
  [], [('el dinero atrae más dinero', 'nota'), ('POBRECITOS', 'sello')],
  comp='monedas en el tercio izquierdo; el sello cae a la derecha, girado',
  son=['monedas que chocan', 'golpe del sello'])
R('Lo que de verdad vacía la cuenta', 'tinta',
  'Una copa de fiesta y un regalo se gastan y desaparecen. Al final, un pavo real abre la cola.',
  [('recorte', 'Copa de champaña', 'champagne glass'),
   ('recorte', 'Pavo real con la cola abierta', 'peacock open tail cutout')],
  [], [('presumir', 'impacto')],
  comp='copa y regalo a la izquierda; el pavo real ocupa el tercio derecho; la palabra abajo a la izquierda',
  meta='el pavo real: presumir es abrir la cola para que te vean')
M('Guitarra con trémolo', 'clean electric guitar, tremolo, reverb, melancholic, slow', 'Whittaker es la historia más triste: una guitarra sola le da el tono')
R('Jack Whittaker se ganó', 'periódico',
  'Ficha de archivo con su nombre. Un listón de Navidad sobre el boleto.',
  ['=@boleto'], ['ficha de archivo', 'listón dibujado'], [('Jack Whittaker', 'impacto'), ('Navidad · 2002', 'nota'), ('+300 millones de dólares', 'impacto')],
  comp='ficha en el tercio izquierdo; el boleto con listón en el derecho',
  son=['cinta adhesiva'])
R('Salió en todos los noticieros', 'video oscuro',
  'Detrás, fotógrafos de prensa disparando sus cámaras.',
  [('video', 'Fotógrafos de prensa disparando sus cámaras con flash', 'press photographers cameras', 'prensa')],
  [], [('para que lo vieran', 'nota')],
  comp='la nota en el tercio izquierdo, abajo',
  son=['obturadores de cámara'])
R('Una noche, afuera de un club', 'papel negro',
  'Un maletín abierto y vacío.',
  [('recorte', 'Maletín de piel abierto y vacío', 'open empty briefcase')],
  [], [('medio millón de dólares', 'impacto')],
  comp='maletín en el tercio derecho, abajo; cifra a la izquierda, arriba, en naranja',
  son=['vidrio que se rompe, lejos', 'alarma de auto, muy baja'])
R('Fue el primero de muchos robos', 'fotocopia',
  'Recortes de periódico se pegan uno encima de otro, cada vez más rápido.',
  [], ['recortes de periódico dibujados, sin texto legible'], [('una y otra vez', 'nota')],
  comp='los recortes se acumulan en el tercio derecho; la nota a la izquierda',
  son=['cinta adhesiva, cada vez más rápido'])
R('Años después, su esposa dijo', 'papel envejecido',
  'El boleto se rasga despacio por la mitad. La frase en serif.',
  ['=@boleto'], [], [('«Ojalá hubiéramos roto ese boleto»', 'poético')],
  comp='boleto en el tercio derecho; la frase a la izquierda con mucho aire',
  color=('papel envejecido', 'es un recuerdo doloroso; el tono cálido lo suaviza'),
  son=['papel que se rasga, lento', 'la guitarra se queda sola'])
M('Marimba y piano', 'marimba, wooden percussion, piano, steady, warm', 'el instructivo es la parte práctica: ritmo constante y claro')
R('Ya viste por dónde se escapa el dinero', 'papel verde',
  'El instructivo se despliega por completo.',
  ['=@instructivo'], [], [('EL INSTRUCTIVO', 'impacto')],
  comp='instructivo en el tercio izquierdo; el título a la derecha',
  entra=('página que se voltea', 'el instructivo se abre como un cuadernillo'),
  son=['papel que se despliega'])
R('Aviso: esto no es asesoría financiera', 'papel negro',
  'Cae un sello naranja. Una nota a mano abajo.',
  [], ['sello naranja'], [('AVISO', 'sello'), ('mi comisión es voluntaria', 'nota')],
  comp='sello arriba a la izquierda; nota abajo a la derecha',
  son=['golpe del sello'])

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 5 · "El instructivo que no viene en el boleto"')
R('Paso uno: cierra la boca', 'papel negro arrugado',
  'El personaje se cierra la boca con un cierre.',
  [('personaje', 'Se cierra la boca con un cierre de chamarra, de un jalón, y guiña un ojo. Humor: secreto de estado.', 'gif', 'cierre')],
  [], [('PASO 1: CIERRA LA BOCA', 'impacto')],
  comp='personaje en el tercio derecho; el paso a la izquierda',
  son=['cierre que se sube'], mark='⚡')
R('Ni a tu mejor amigo', 'tinta',
  'Un celular con el chat del grupo de la familia. Una X naranja lo tacha.',
  [('recorte', 'Celular de frente con la pantalla vacía', 'smartphone front blank screen', 'celular')],
  ['chat dibujado', 'X naranja'], [('el grupo de la familia', 'nota')],
  comp='celular en el tercio izquierdo, un poco girado; nota a la derecha',
  son=['notificaciones de chat, varias', 'marcador al tachar'])
R('Edwin Castro se ganó', 'periódico',
  'Ficha de archivo con su nombre y el premio.',
  ['=@boleto'], ['ficha de archivo'], [('Edwin Castro · California, 2022', 'nota'), ('+2 mil millones de dólares', 'impacto')],
  comp='ficha en el tercio derecho; el premio a la izquierda, arriba',
  son=['cinta adhesiva'])
R('Pero en California el nombre del ganador', 'video oscuro',
  'Regresan los fotógrafos de prensa. Sello amarillo.',
  ['=@prensa'], ['sello amarillo'], [('NOMBRE PÚBLICO', 'sello')],
  comp='sello en el tercio izquierdo, girado',
  son=['obturadores', 'golpe del sello'])
M('Cello y drone', 'solo cello, low drone, sad, very slow', 'la historia de Chiapas pide respeto: todo baja')
R('Y aquí en México también hay historias', 'papel envejecido',
  'Mapa de México en línea blanca; un punto en Chiapas. Al lado, la foto de una escuelita rural.',
  [('foto', 'Escuela rural pequeña en un pueblo de montaña de México, sin letreros legibles', 'rural school mexico village')],
  ['mapa de México', 'punto en Chiapas'], [('Chiapas, 2020', 'nota'), ('20 millones de pesos', 'impacto')],
  comp='mapa en el tercio izquierdo; foto en el derecho, pegada con cinta',
  color=('papel envejecido', 'es una historia de un pueblo; el tono de papel viejo la hace íntima'),
  son=['la música baja', 'cinta adhesiva'])
R('Tiempo después, varias familias denunciaron', 'papel negro',
  'Una maleta vieja junto a una puerta cerrada. Nada más.',
  [('recorte', 'Maleta vieja de tela o cartón, cerrada', 'old suitcase vintage')],
  ['puerta cerrada dibujada'], [],
  comp='la maleta abajo a la derecha, pequeña, con mucho espacio negativo',
  meta='la maleta: las familias que tuvieron que irse',
  son=['silencio, solo el cello'])
M('Marimba y piano (regresa)', 'marimba, wooden percussion, piano, steady, warm', 'regresa el instructivo después de la pausa triste')
R('Por eso hay quien se lo toma muy en serio', 'fotocopia',
  'Regresa la credencial con el antifaz. Ficha a mano.',
  ['=@antifaz'], ['credencial vacía'], [('Jamaica, 2019', 'nota'), ('«A. Campbell»', 'impacto')],
  comp='credencial en el tercio derecho; ficha a la izquierda',
  son=['máquina de escribir'])
R('con una máscara de película de terror', 'papel negro arrugado',
  'Al antifaz le sale una capa negra dibujada, y unos guantes.',
  ['=@antifaz'], ['capa y guantes dibujados'], [('capa y guantes negros', 'nota')],
  comp='antifaz y capa en el tercio izquierdo, grandes; nota a la derecha, abajo',
  son=['tela que ondea'])
R('Exagerado, sí', 'papel verde',
  'Regresa la mano que pide, pero no sabe hacia dónde voltear.',
  ['=@mano_pide'], ['signo de interrogación chiquito'], [('¿alguien le ha pedido prestado?', 'nota')],
  comp='la mano entra por la derecha y gira, perdida; la pregunta a la izquierda',
  son=['silencio corto antes de «nadie sabe»'])
R('Paso dos: rodéate de expertos', 'papel negro arrugado',
  'El abogado entra junto a un asesor.',
  ['=@abogado', ('recorte', 'Asesor financiero con traje y carpeta, de cuerpo entero', 'financial advisor suit full body')],
  [], [('PASO 2: EXPERTOS', 'impacto')],
  comp='los dos en el tercio derecho; el paso a la izquierda',
  son=['pasos sobre piso'])
R('Expertos de verdad, ¿eh?', 'tinta',
  'Regresa el apretón de manos, con una X naranja.',
  ['=@trato'], ['X naranja'], [('no tu compadre el de los seguros', 'nota')],
  comp='apretón a la izquierda; nota a la derecha, abajo',
  son=['marcador al tachar'])
R('Hay despachos que llevan décadas', 'pintura',
  'Regresa la pintura del abogado del pueblo.',
  ['=@abogado_pintura'], ['flecha amarilla'], [('décadas de experiencia', 'nota')],
  comp='la nota abajo a la derecha, con la flecha hacia el abogado',
  color=('los ocres de la pintura', 'regresa el despacho del abogado del pueblo'),
  son=['murmullo'])
R('Paso tres: separa tu dinero de tu nombre', 'fotocopia',
  'Una etiqueta con «tu nombre» se despega de una caja fuerte y se va volando.',
  [('recorte', 'Caja fuerte de metal con la puerta abierta, vacía', 'open safe vault', 'caja')],
  ['etiqueta que se despega'], [('PASO 3: FIDEICOMISO', 'impacto'), ('tu nombre', 'nota')],
  comp='caja fuerte en el tercio izquierdo; la etiqueta se va por la derecha',
  meta='la etiqueta que se despega: el dinero ya no está a tu nombre',
  son=['etiqueta que se despega', 'puerta de caja fuerte'])
R('Así, al que quiera demandarte', 'papel negro',
  'La caja fuerte se cierra. El mazo rebota contra ella.',
  ['=@caja', '=@mazo'], [], [('así lo hacen las familias ricas', 'nota')],
  comp='caja en el tercio derecho; mazo que rebota desde la izquierda',
  son=['golpe metálico'])
R('Paso cuatro: ponlo a trabajar', 'papel verde',
  'Un colchón viejo. Los billetes debajo se van encogiendo.',
  [('recorte', 'Colchón viejo, de lado', 'old mattress cutout')],
  ['billetes dibujados que se encogen'], [('PASO 4: PONLO A TRABAJAR', 'impacto'), ('inflación', 'nota')],
  comp='colchón en el tercio derecho, abajo; el paso arriba a la izquierda',
  son=['resortes de colchón'])
R('Invierte en cosas sólidas y aburridas', 'video oscuro',
  'Detrás, pantallas de la bolsa. Encima, las fichas del casino con un antifaz.',
  [('video', 'Pantallas con gráficas y números de la bolsa de valores', 'stock market screens'), '=@fichas', '=@antifaz'],
  [], [('el casino disfrazado', 'nota')],
  comp='fichas con antifaz en el tercio izquierdo; nota a la derecha',
  meta='las fichas con antifaz: el casino disfrazado de inversión',
  son=['murmullo de oficina de bolsa, bajo'])
R('Paso cinco: págate un sueldo', 'pizarrón verde',
  'Una calculadora. La regla se escribe en gis.',
  [('recorte', 'Calculadora de escritorio vieja, con botones grandes', 'vintage desk calculator')],
  ['cuenta en gis'], [('PÁGATE UN SUELDO', 'impacto'), ('del 2 al 5 % al año', 'nota')],
  comp='calculadora en el tercio izquierdo, abajo; la regla a la derecha',
  son=['teclas de calculadora', 'gis'])
R('y dejar que lo demás siga creciendo', 'papel verde',
  'Una planta en maceta crece despacio.',
  [('recorte', 'Planta pequeña en maceta de barro', 'potted plant small clay pot')],
  [], [('lo demás sigue creciendo', 'nota')],
  comp='la maceta abajo a la izquierda; la planta crece hacia arriba, con aire a la derecha',
  son=['tierra, muy suave'])
R('Con tus ciento cincuenta millones', 'papel negro arrugado',
  'El personaje, feliz, comiendo tacos.',
  [('personaje', 'Sentado, comiendo un taco con los ojos cerrados de felicidad, relajado, con otro taco esperando en la mano. Humor: la paz total.', 'imagen', 'tacos')],
  [], [('de 250 mil a 600 mil al mes', 'impacto'), ('para siempre', 'nota')],
  comp='personaje en el tercio derecho; cifra a la izquierda, arriba; nota abajo',
  son=['caja registradora suave', 'ambiente de taquería, bajo'])
R('Y paso seis: piensa bien dónde vivir', 'papel envejecido',
  'Un globo terráqueo antiguo gira. Al lado, la foto de un puerto con yates entre montañas.',
  [('recorte', 'Globo terráqueo antiguo de escritorio', 'vintage desk globe'),
   ('foto', 'Puerto con barcos en el Mediterráneo, con edificios en la montaña (tipo Mónaco)', 'monaco harbor')],
  [], [('PASO 6: DÓNDE VIVIR', 'impacto')],
  comp='globo en el tercio izquierdo; foto a la derecha, pegada con cinta',
  color=('papel envejecido', 'parece un mapa de navegación antiguo'),
  son=['globo que gira'])
R('En muchos países basta con vivir ahí', 'papel negro',
  'Un calendario dibujado: se tachan los días, uno tras otro.',
  [], ['calendario dibujado'], [('6 meses y 1 día', 'nota')],
  comp='calendario en el tercio derecho; nota a la izquierda, abajo',
  son=['marcador, tachones rápidos'])
R('Eso sí, cada país tiene sus reglas', 'tinta',
  'Una flecha amarilla curva regresa hasta el abogado.',
  ['=@abogado'], ['flecha amarilla curva'], [('regresa al paso 2', 'nota')],
  comp='abogado en el tercio izquierdo; la flecha nace a la derecha y da la vuelta',
  son=['marcador'])

# ────────────────────────────────────────────────────────────────
S('SECCIÓN 6 · Cierre: "Nadie le dio el instructivo"')
M('Piano y cuerdas', 'solo piano, soft strings, reflective, warm, slow', 'el cierre baja el ritmo para que las últimas frases se escuchen')
R('Claro, para casi todos nosotros', 'papel verde',
  'Se dibuja un número uno enorme a mano. A su lado, una nota.',
  [], ['número uno dibujado'], [('el verdadero paso', 'nota'), ('tener el millón', 'impacto')],
  comp='el uno en el tercio izquierdo; los textos a la derecha, uno arriba y otro abajo',
  entra=('fundido lento desde negro', 'empieza el cierre: baja el ritmo'),
  son=['marcador grueso'])
R('Steve Jobs fundó Apple', 'papel negro',
  'Una computadora de escritorio de los años ochenta.',
  [('recorte', 'Computadora de escritorio de los años 80, beige, sin logos visibles', 'vintage beige computer 1980s')],
  [], [('la empresa más valiosa', 'nota')],
  comp='computadora en el tercio derecho; nota a la izquierda',
  son=['teclado viejo'], mark='⚡')
R('Vino de un estudio de animación chiquito', 'cartón',
  'Una claqueta y un carrete de película.',
  [('recorte', 'Claqueta de cine', 'film clapperboard'),
   ('recorte', 'Carrete de película antiguo', 'vintage film reel')],
  [], [('1986', 'nota'), ('$10 millones de dólares', 'impacto')],
  comp='claqueta a la izquierda, carrete a la derecha más abajo; textos arriba',
  color=('kraft del cartón', 'el estudio empezó chiquito, como algo hecho en casa'),
  son=['claqueta', 'proyector, muy bajo'])
R('Años después se lo vendió a Disney', 'fotocopia',
  'Dos barras: la de la animación llega al doble que la de las computadoras.',
  [], ['dos barras'], [('animación', 'nota'), ('computadoras', 'nota'), ('el doble', 'impacto')],
  comp='barras en el tercio derecho; la palabra grande arriba a la izquierda',
  son=['clicks de la gráfica'])
R('Ni lotería, ni herencia', 'papel verde',
  'Bloques de madera se apilan en escalera. Arriba crece un brote dibujado.',
  [('recorte', 'Bloques de madera de construcción apilados', 'wooden building blocks')],
  ['brote dibujado'], [('algo que se construye', 'nota')],
  comp='escalera subiendo de abajo a la izquierda hacia arriba a la derecha',
  meta='la escalera de bloques: la riqueza que se arma pieza por pieza',
  son=['bloques de madera, uno por uno'])
R('Y regresemos con Bud Post', 'papel envejecido',
  'Regresa la ficha del inicio. La frase en serif, letra por letra.',
  [], ['ficha de archivo del inicio'], [('«Era más feliz cuando estaba quebrado»', 'poético')],
  comp='la frase en el tercio izquierdo con mucho aire; la ficha pequeña abajo a la derecha',
  color=('papel envejecido', 'cerramos con la misma ficha del principio'),
  son=['la música se queda en una nota', 'silencio antes de la frase'], mark='🪝')
R('Yo no creo que a Bud le sobrara el dinero', 'papel negro',
  'Se tacha «el dinero». Entra el personaje sosteniendo el instructivo.',
  ['=@instructivo', ('personaje', 'De pie, tranquilo, sostiene el instructivo doblado contra el pecho y mira a la cámara con una sonrisa serena. Humor: confianza, sin presumir.', 'imagen', 'instructivo')],
  ['tachón'], [('el dinero', 'nota'), ('el instructivo', 'impacto')],
  comp='personaje en el tercio derecho; los textos a la izquierda, el tachado arriba',
  son=['marcador al tachar', 'papel'])
R('La suerte te puede dar millones', 'papel negro arrugado',
  'Una luna recortada baja y sube un sol dibujado. La frase en serif.',
  [('recorte', 'Luna llena, foto recortada', 'full moon cutout')],
  ['sol dibujado'], [('Conservarlos se hace a la luz del día.', 'poético')],
  comp='la luna baja por la derecha, el sol sube por la izquierda; la frase abajo a la izquierda',
  meta='la noche es la suerte; el día son las decisiones',
  son=['grillos que se vuelven pájaros, muy suave'])
R('Y si mañana te toca a ti', 'papel verde',
  'El personaje, pensativo, mira de reojo a la cámara.',
  [('personaje', 'Con un dedo en la barbilla, pensando, y mira de reojo a la cámara con complicidad. Humor: «¿a quién le diría?».', 'gif', 'pensativo')],
  [], [('¿a quién se lo contarías primero?', 'nota')],
  comp='personaje en el tercio izquierdo; pregunta a la derecha',
  son=['lápiz'])
R('Suscribirte es una de esas decisiones', 'papel negro',
  'Un botón de suscribirse dibujado a mano. Una palomita amarilla lo marca.',
  [], ['botón dibujado', 'palomita amarilla'], [('no te deja en bancarrota', 'nota')],
  comp='botón en el tercio derecho, abajo; nota a la izquierda',
  son=['click', 'palomita'])
