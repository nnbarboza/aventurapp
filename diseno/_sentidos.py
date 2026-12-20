# Chewie va al neurólogo — Ciencia. Los 5 sentidos y las funciones vitales (3º de primaria).
import json
AID, PRE = 'sentidos', 'SENTIDOS'

AVENTURA = dict(id=AID, titulo='Chewie va al neurólogo', epoca='Los sentidos y las funciones vitales',
  intro='Chewie amanece rarísimo: no huele sus pipas y no viene cuando lo llamas. Lo llevas a la consulta del Tío Andrés, que es neurólogo: el médico de los nervios y del cerebro. Antes de examinar a Chewie, el tío hará contigo las pruebas de los cinco sentidos. ¡Consíguelos todos para descubrir qué le pasa!',
  color='#8FC1E3', emoji='🩺', kit=AID, categoria='ciencia', activa=True, orden=2,
  imagen=AID + '_portada.webp', quiz_n=10, mochila='Tus sentidos', mochila_emoji='🖐️')

OBJETOS = [
 ('vista','La vista','👁️','Tus ojos: captan la luz, los colores y las formas.','El ojo capta la luz y el nervio óptico lleva el mensaje al cerebro.'),
 ('oido','El oído','👂','Tus oídos: captan los sonidos.','El sonido es una vibración: hace vibrar el tímpano y llega al caracol, que avisa al cerebro.'),
 ('olfato','El olfato','👃','Tu nariz: capta los olores.','Arriba del todo de la nariz está la pituitaria amarilla, que capta los olores.'),
 ('gusto','El gusto','👅','Tu lengua: capta los sabores.','La lengua tiene miles de papilas gustativas. Notan cinco sabores: dulce, salado, ácido, amargo y umami.'),
 ('tacto','El tacto','✋','Tu piel: nota el frío, el calor, la presión y el dolor.','La piel es el órgano más grande del cuerpo, y es el órgano del tacto.'),
]
TODOS = 'vista,oido,olfato,gusto,tacto'

def D(num, titulo, texto, dato, a, b, c=None, obtiene='', sonido=''):
    return dict(num=num, tipo='decision', titulo=titulo, texto=texto, dato=dato, a=a, b=b, c=c, obtiene=obtiene, sonido=sonido)
def F(num, titulo, texto, dato, sonido, tipo='fin'):
    return dict(num=num, tipo=tipo, titulo=titulo, texto=texto, dato=dato, a=None, b=None, c=None, obtiene='', sonido=sonido)
def O(texto, destino, **x): return (texto, destino, x)

ESC = [
 D(1,'Chewie está raro','Esta mañana Chewie está rarísimo. Le pones sus pipas favoritas y ni las huele. Lo llamas: «¡Chewie!»… y no viene. Está hecho una bolita, con el hocico mojado. Tu tío Andrés es neurólogo: el médico que cuida los nervios y el cerebro.',
   'Los nervios son como cables que llevan mensajes de todo el cuerpo al cerebro, y del cerebro a todo el cuerpo.',
   O('Llevar a Chewie a la consulta del Tío Andrés',2), O('Animarlo con un trocito de chocolate',3)),
 D(3,'Merienda equivocada','Le acercas un trocito de chocolate… y Chewie ni lo huele. Papá lo ve y te lo cambia por una pipa: «El chocolate no es bueno para los hámsters. Mejor que lo vea el tío Andrés».',
   'El chocolate tiene una sustancia que es mala para hámsters, perros y gatos. Nunca se lo des.',
   O('Ir a la consulta del Tío Andrés',2), None),
 D(2,'La sala de espera','En la sala de espera hay una planta junto a la ventana, una pecera con un pez naranja, un robot aspirador que va de aquí para allá y un oso de peluche. En la puerta hay un cartel: «Consulta solo para seres vivos». El Tío Andrés asoma y te guiña un ojo: «A ver, ¿quién de aquí puede entrar?».',
   'Todos los seres vivos nacen, crecen, se reproducen y mueren.',
   O('El robot: ¡se mueve solo y esquiva las paredes!',4), O('La planta y el pez, aunque la planta no se mueva',5)),
 F(4,'Paciente de pilas','El robot entra en la consulta, se traga el algodón de las pruebas y se queda atascado debajo de la camilla. El tío se ríe: «Se mueve, pero no está vivo. ¡Lo han fabricado en una fábrica!».',
   'Un robot no nace, no crece ni tiene crías. Por mucho que se mueva, no es un ser vivo.','¡BRRRUM!'),
 D(5,'Las tres funciones','«¡Muy bien!», dice el tío. «Todos los seres vivos hacen tres cosas, las funciones vitales. Nutrición: tomar lo que necesitan para vivir. Relación: notar lo que pasa a su alrededor y responder. Reproducción: tener crías o nuevas plantas.» Señala la planta: «Ella se alimenta con agua, aire y la luz del sol. ¿Y tú?».',
   'La planta también se relaciona: sus hojas y sus tallos se giran hacia la luz.',
   O('¡Yo también! Me pongo al sol a comer luz',6), O('Yo tengo que comer alimentos, beber agua y respirar aire',7)),
 F(6,'Comiendo sol','Te pones al sol con la boca abierta… y al rato solo has conseguido tener hambre y la nariz roja como un tomate. Chewie te mira desde su caja como diciendo: «¿Qué haces?».',
   'Solo las plantas fabrican su alimento con la luz del sol. Las personas y los animales tenemos que comer alimentos.','¡GRRR!'),
 D(7,'El camino del mensaje','Entráis en la consulta. En la pared hay una lámina. «Así funciona la relación», explica el tío. «Los sentidos captan lo que pasa. Los nervios llevan el mensaje al cerebro. El cerebro decide qué hacer y manda otro mensaje a los músculos, que mueven los huesos. Antes de examinar a Chewie, te enseño las pruebas contigo. ¡Así verá que no duelen!»',
   'Los mensajes de los nervios son señales eléctricas: algunas viajan a más de 400 kilómetros por hora.',
   O('Empezar por los ojos y los oídos',9), O('Empezar por la nariz y la lengua',15), O('Empezar por la piel y los reflejos',21)),
 D(8,'¿Qué prueba toca?','El tío Andrés abre su maletín: una linterna, un diapasón, unos frascos de olores, unos goteros, un algodón y un martillito de goma. «¿Qué prueba hacemos ahora?» Mira tu mochila de sentidos para saber cuáles te faltan.',
   'Cada sentido tiene su órgano: los ojos, los oídos, la nariz, la lengua y la piel.',
   O('Los ojos y los oídos',9), O('La nariz y la lengua',15), O('La piel y los reflejos',21)),

 # --- ojos y oídos ---
 D(9,'Dentro del ojo','El tío señala la lámina del ojo: «La luz entra por la córnea, que es transparente. Pasa por la pupila, el agujerito negro del centro del iris, que es la parte de color. Después la lente del ojo, el cristalino, la enfoca en la retina, al fondo. Y el nervio óptico lleva el mensaje al cerebro». Te ilumina el ojo con su linterna: en el espejo ves que tu pupila se hace pequeñita. Por la ventana entra un sol fortísimo.',
   'La pupila se hace pequeña con mucha luz y grande en la oscuridad, para que entre la luz justa.',
   O('Mirar el sol fijamente para ver cómo se cierra la pupila',10), O('No mirar nunca el sol y seguir con la prueba',11, obtiene='vista')),
 F(10,'Manchas de colores','Miras el sol un momento… y empiezas a ver manchas verdes por todas partes. Hasta la cara del tío parece verde. «¡Al sol no se le mira nunca!», dice, y te pone sus gafas de sol.',
   'Mirar el sol directamente puede dañar la retina para siempre. Ni siquiera con gafas de sol se puede mirar.','¡AY!'),
 D(11,'La imagen al revés','«¿Sabes un secreto?», dice el tío. «En la retina, la imagen llega al revés, cabeza abajo. ¡Es el cerebro quien le da la vuelta!» Has conseguido la vista. Ahora saca un diapasón, una especie de tenedor de metal de dos puntas: «Para que suene, hay que hacerlo vibrar. ¿Cómo lo hago?».',
   'Lo que vemos no lo vemos con los ojos solos: el cerebro interpreta el mensaje que le llega de la retina.',
   O('Con un golpecito suave contra la rodilla',12), O('Golpeándolo muy fuerte contra la mesa: así sonará más rato',13)),
 D(12,'Dentro del oído','¡MMMMM! El diapasón vibra y hace vibrar el aire. El tío señala la lámina del oído: «El sonido entra por la oreja, que lo recoge, y viaja por el conducto auditivo. Al fondo hace vibrar el tímpano, una piel finita como la de un tambor. El tímpano mueve tres huesecillos: martillo, yunque y estribo. Ellos pasan la vibración al caracol, que avisa al cerebro por el nervio auditivo». De repente te pica la oreja.',
   'El estribo es el hueso más pequeño de todo el cuerpo: mide unos 3 milímetros, como un grano de arroz.',
   O('Rascarte con un bastoncillo de algodón, bien hasta el fondo',14), O('Limpiarte solo la parte de fuera de la oreja',27, obtiene='oido')),
 F(13,'¡CLANG!','¡CLANG! El diapasón rebota en la mesa, vuelca el café del tío y Chewie sale disparado a esconderse debajo de la bata. El tío se ríe: «Con un golpecito suave ya vibra. ¡Es un instrumento, no un martillo!».',
   'El sonido es una vibración. Un diapasón vibra siempre a la misma velocidad: por eso suena siempre la misma nota.','¡CLANG!'),
 F(14,'¡Quieta ahí!','El tío te para la mano justo a tiempo: «¡Nunca metas nada dentro de la oreja! Podrías hacerte daño en el tímpano». Te quedas con el bastoncillo en el aire y la prueba se acaba.',
   'La cera de los oídos no es suciedad: protege el oído del polvo y de los bichitos, y sale sola hacia fuera.','¡STOP!'),

 # --- nariz y lengua ---
 D(15,'Dentro de la nariz','El tío señala la lámina de la nariz: «El aire entra por los orificios nasales, a las fosas nasales. Los pelitos y el moco atrapan el polvo. Arriba del todo está la pituitaria amarilla: capta los olores y avisa al cerebro por el nervio olfativo». Te da tres frascos para que los huelas con los ojos cerrados.',
   'La nariz puede distinguir muchísimos olores distintos: ¡miles!',
   O('Meter la nariz dentro del frasco y aspirar muy fuerte',16), O('Abanicar el olor con la mano hacia la nariz',17, obtiene='olfato')),
 F(16,'¡ACHÍS!','Metes la nariz y aspiras fortísimo… ¡era pimienta! ¡ACHÍS, ACHÍS, ACHÍS! Estornudas tantas veces que el algodón sale volando y Chewie acaba blanco como un muñeco de nieve.',
   'Los científicos y los médicos huelen los frascos abanicando con la mano: así no se mete de golpe algo que pique.','¡ACHÍS!'),
 D(17,'Dentro de la lengua','Has adivinado los tres olores: café, plátano y naranja. Ahora toca la lámina de la lengua: «La lengua está llena de papilas gustativas. Notan cinco sabores: dulce, salado, ácido, amargo y umami, que es el sabor sabroso del queso o del jamón». Coge un gotero de agua con azúcar: «Te pondré una gota en la parte de atrás de la lengua. ¿La notarás?».',
   'Las papilas gustativas están repartidas por toda la lengua, desde la punta hasta el fondo.',
   O('No: lo dulce solo se nota en la punta de la lengua',18), O('Sí: toda la lengua nota todos los sabores',19, obtiene='gusto')),
 F(18,'¡Dulce por todas partes!','Lo dices tan segura que Chewie lo apunta en la libreta… pero la gota te sabe dulcísima. El tío sonríe: «Durante años se explicó así, con un sabor en cada zona. Hoy sabemos que toda la lengua nota todos los sabores».',
   'Todas las papilas de la lengua pueden notar los cinco sabores: dulce, salado, ácido, amargo y umami.','¡OPS!'),
 D(19,'El truco de la nariz','«Ahora un experimento», dice el tío. «Tápate la nariz y come este trocito de manzana.» Masticas… ¡y casi no sabe a nada! Te destapas la nariz: ¡manzana! Chewie levanta las orejas. El tío pregunta: «¿Por qué crees que pasa?».',
   'El olfato y el gusto trabajan en equipo. Por eso, cuando estás resfriado, la comida casi no te sabe a nada.',
   O('Porque gran parte del sabor lo notamos con la nariz: ¡es una pista para Chewie!',27), O('Porque la manzana sabe poco: con una cebolla cruda, que sabe fuerte, sí lo notaré',20)),
 F(20,'Lágrimas de cebolla','Con la nariz tapada, la cebolla casi parece una manzana: ¡tampoco sabe a nada! Pero en cuanto te destapas… ¡qué picor! Lloras a moco tendido y Chewie te pasa un pañuelo.',
   'Sin olfato, hasta la cebolla sabe a poco. Y al cortarla sale un gas que irrita los ojos: por eso hace llorar.','¡BUAAA!'),

 # --- piel y reflejos ---
 D(21,'Dentro de la piel','El tío señala la lámina de la piel: «La piel tiene capas. Fuera está la epidermis y debajo, la dermis. En la dermis hay unos sensores diminutos que notan el frío, el calor, la presión y el dolor». Cierras los ojos. Te toca con el algodón, con el diapasón frío… y luego con dos palillos a la vez. «¿Dónde crees que notarás mejor los dos palillos?»',
   'La piel es el órgano más grande del cuerpo. La de un adulto, extendida, ocuparía unos 2 metros cuadrados: como una toalla de playa grande.',
   O('En la yema del dedo',23, obtiene='tacto'), O('En la espalda',22)),
 F(22,'¿Uno o dos?','El tío te toca la espalda con los dos palillos. «¡Uno!», dices segurísima. Abres los ojos: ¡eran dos! Chewie se tapa la boca para no reírse.',
   'En la espalda hay pocos sensores. En las yemas de los dedos y en los labios hay muchísimos: por eso son lo más sensible.','¡JI, JI!'),
 D(23,'El martillito','¡Has notado los dos palillos con la yema del dedo! Te sientas en la camilla con las piernas colgando. El tío saca un martillito de goma: «Te daré un golpecito justo debajo de la rodilla. ¿Qué crees que pasará?».',
   'Con las yemas de los dedos, las personas ciegas pueden leer en braille: unas letras hechas con puntitos en relieve.',
   O('Nada: la pierna solo se mueve si yo quiero',24), O('La pierna se moverá sola, sin que yo lo decida',25)),
 F(24,'La zapatilla voladora','Estás tan segura que esperas tan tranquila… ¡TOC! La pierna da una patada ella sola y tu zapatilla sale volando hasta la pecera. El pez la mira con cara de susto.',
   'Los reflejos son muy difíciles de frenar: el cuerpo los hace solo, sin esperar a que tú lo decidas.','¡PLOF!'),
 D(25,'¡Un reflejo!','¡TOC! La pierna da una patadita ella sola, tal como pensabas. «Eso es un reflejo», dice el tío, y te enseña la lámina. «¿Quién crees que ha dado la orden tan rápido?» Toca los números de la lámina para descubrirlo.',
   'Los reflejos nos protegen: parpadear cuando algo se acerca al ojo también es un reflejo.',
   O('La médula espinal, sin esperar al cerebro',27), O('El cerebro, como siempre',26)),
 F(26,'¡AY, AY!','«¡El cerebro!», dices, y coges el martillito para demostrarlo en la rodilla del tío… pero se te escapa y le cae en el pie. «¡AY, AY!», salta el tío a la pata coja. «Ha sido la médula», se ríe. «El cerebro se ha enterado después.»',
   'En un reflejo, la médula espinal responde sola. Por eso, si tocas algo que quema, quitas la mano antes de notar el dolor.','¡AY!'),

 # --- libreta y diagnóstico ---
 D(27,'La libreta del tío','El tío Andrés apunta en su libreta todo lo que has aprendido. «Para examinar bien a Chewie necesitamos los cinco sentidos.» Mira tu mochila: ¿los tienes todos?',
   'Además de los cinco sentidos, el oído interno nos da el equilibrio: por eso, si das muchas vueltas, te mareas.',
   O('Hacer otra prueba',8), O('¡Examinar ya a Chewie!',29, requiere=TODOS, sino=28)),
 D(28,'¡Faltan sentidos!','El tío mira tu mochila: «Todavía no los tienes todos. Si no sabemos cómo funciona cada sentido, no podremos descubrir cuál le falla a Chewie».',
   'Los médicos examinan siempre todos los sentidos, uno por uno, para no dejarse nada.',
   O('Volver a las pruebas',8), O('Repasar la libreta',27)),
 D(29,'El examen de Chewie','El tío pone a Chewie en la camilla: «Soy médico de personas, pero vamos a mirar». La linterna: sus pupilas se hacen pequeñas. El diapasón: mueve las orejitas. Lo tocas con el algodón: se le eriza el pelo. Pero le acercas una pipa a la nariz… y ni se inmuta. Y tiene el hocico lleno de mocos.',
   'Los hámsters ven muy poco: para encontrar la comida se guían sobre todo por el olfato.',
   O('¡Necesita gafas!',30), O('Tiene la nariz tapada: por eso no huele y la comida no le sabe a nada',31)),
 F(30,'Chewie con gafas','Le pones a Chewie unas gafas de muñeca. Se choca con la pecera, con el peluche y con el pie del tío. Y la pipa sigue sin interesarle nada.',
   'Los hámsters ven bastante borroso de por sí. Lo importante para ellos es el olfato: si no huelen, no encuentran la comida.','¡TOC!'),
 D(31,'¡Diagnóstico!','«¡Muy bien, doctora!», dice el tío. «Chewie está resfriado. Con la nariz tapada no huele, y sin olfato la comida no le sabe a nada. ¿Y por qué no venía cuando lo llamabas? ¡Porque los hámsters duermen de día! Son animales de noche.» Ahora hay que cuidarlo.',
   'Los hámsters se pueden contagiar del resfriado de las personas. Si estás resfriado, lávate las manos antes de cogerlo.',
   O('Darle un poquito de tu jarabe para la tos',32), O('Llevarlo al veterinario, el médico de los animales',33)),
 F(32,'¡Ese jarabe no!','El tío te para justo a tiempo: «¡Las medicinas de las personas pueden ser muy peligrosas para los animales!». Guarda el jarabe en lo más alto del armario.',
   'Las medicinas solo las da un médico, y a los animales, solo el veterinario.','¡STOP!'),
 F(33,'¡Chewie se cura!','La veterinaria confirma el diagnóstico: un resfriado. Chewie necesita estar calentito, tranquilo y con agua fresca. A los pocos días, una noche, oyes un ruidito: ¡Chewie está olfateando sus pipas y se las come todas! El tío Andrés te regala su martillito: «Para la futura neuróloga de la familia».',
   'Los neurólogos cuidan el cerebro, la médula espinal y los nervios: todo lo que lleva los mensajes de los sentidos.','¡HURRA!', tipo='final'),
]

QUIZ = [
 (AID,2,1,'¿Qué hacen todos los seres vivos?','Nacen, crecen, se reproducen y mueren','Se mueven con pilas','Hablan'),
 (AID,5,1,'¿Cuáles son las tres funciones vitales?','Nutrición, relación y reproducción','Comer, dormir y jugar','Ver, oír y oler'),
 (AID,5,1,'¿Quién fabrica su propio alimento con la luz del sol?','Las plantas','Las personas','Los hámsters'),
 (AID,9,1,'¿Qué órgano usamos para la vista?','Los ojos','La piel','La nariz'),
 (AID,15,1,'¿Qué órgano usamos para el olfato?','La nariz','La lengua','Los oídos'),
 (AID,21,1,'¿Cuál es el órgano del tacto?','La piel','Los dedos','El cerebro'),
 (AID,7,2,'¿Quién lleva los mensajes de los sentidos al cerebro?','Los nervios','Los huesos','La sangre'),
 (AID,9,2,'¿Qué le pasa a la pupila cuando hay mucha luz?','Se hace pequeña','Se hace grande','Cambia de color'),
 (AID,9,2,'¿Cómo se llama la parte de color del ojo?','El iris','La retina','La córnea'),
 (AID,12,2,'¿Qué piel finita vibra dentro del oído, como un tambor?','El tímpano','El caracol','La pupila'),
 (AID,17,2,'¿Dónde nota la lengua los sabores?','En toda la lengua','Solo en la punta','Solo a los lados'),
 (AID,17,2,'¿Cuáles son los cinco sabores?','Dulce, salado, ácido, amargo y umami','Dulce, salado, frío, caliente y picante','Dulce, salado, rojo, verde y azul'),
 (AID,11,3,'¿Cómo llega la imagen a la retina?','Al revés, cabeza abajo','Del derecho','En blanco y negro'),
 (AID,12,3,'¿Cuál es el hueso más pequeño del cuerpo?','El estribo, en el oído','El meñique del pie','La rótula'),
 (AID,15,3,'¿Qué parte de la nariz capta los olores?','La pituitaria amarilla','Los pelitos de la nariz','El tímpano'),
 (AID,25,3,'¿Quién responde en un reflejo, sin esperar al cerebro?','La médula espinal','El estómago','El corazón'),
 (AID,19,3,'¿Por qué la comida no sabe a nada con la nariz tapada?','Porque gran parte del sabor se nota con el olfato','Porque la lengua se duerme','Porque la comida se enfría'),
]

exec(open('/home/claude/gen/tail.py').read())
