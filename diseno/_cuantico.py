# El Cuantiscopio de Abu Juan — Ciencia. Introducción al mundo cuántico para 3º de primaria.
import json
AID, PRE = 'cuantico', 'CUANTICO'

AVENTURA = dict(id=AID, titulo='El Cuantiscopio', epoca='El mundo cuántico',
  intro='Abu Juan, que enseña física cuántica en la facultad de medicina, te presta su invento: el Cuantiscopio. Con Chewie, viajarás con la imaginación a lo más pequeño del universo, donde las cosas se portan de forma rarísima.',
  color='#B9A7E8', emoji='⚛️', kit='cuantico', categoria='ciencia', activa=True, orden=1,
  imagen='cuantico_portada.webp', quiz_n=10, mochila='', mochila_emoji='')

OBJETOS = [
 ('linterna','Linterna','🔦','La linterna de Abu Juan. Su luz viaja en paquetitos.','La luz viaja en paquetitos de energía llamados fotones. Lo descubrió Albert Einstein en 1905.'),
 ('iman','Imán','🧲','El imán de la nevera de Abu Juan.','Los protones del centro de los átomos se portan como imanes diminutos.'),
 ('moneda','Moneda','🪙','Una moneda para hacer experimentos.','Una moneda girando en la mesa no es cara ni cruz… hasta que cae. Se parece un poquito a lo que hacen los electrones.'),
]

def D(num, titulo, texto, dato, a, b, c=None, obtiene='', sonido=''):
    return dict(num=num, tipo='decision', titulo=titulo, texto=texto, dato=dato, a=a, b=b, c=c, obtiene=obtiene, sonido=sonido)
def F(num, titulo, texto, dato, sonido, tipo='fin'):
    return dict(num=num, tipo=tipo, titulo=titulo, texto=texto, dato=dato, a=None, b=None, c=None, obtiene='', sonido=sonido)
def O(texto, destino, **x): return (texto, destino, x)

ESC = [
 D(1,'El Cuantiscopio','Abu Juan te espera en su despacho de la facultad. Saca unas gafas muy raras: «Es el Cuantiscopio. Es un viaje de imaginación: nadie puede ver un átomo con unas gafas, pero así es como se portan las cosas más pequeñas del universo. Los físicos de verdad también hacen estos viajes: se llaman experimentos mentales». Te da su linterna y Chewie se sube a tu hombro. ¿Por dónde empiezas?',
   'Todo lo que existe está hecho de átomos: tú, Chewie, el aire que respiras y hasta esta pantalla.',
   O('Mirar dentro de una gota de agua',2), O('Mirar dentro del imán de la nevera',16), obtiene='linterna'),
 D(2,'Una gota llena','Te pones el Cuantiscopio y miras una gota de agua. ¡Está llena de bolitas que se empujan sin parar! Son moléculas de agua: cada una tiene un átomo grande de oxígeno y dos pequeños de hidrógeno, como una cabeza con dos orejas.',
   'Una sola gota de agua tiene unos 1.700 trillones de moléculas: más que todos los granos de arena de todas las playas del mundo.',
   O('Entrar dentro de un átomo de hidrógeno',4), O('Agarrarte a una molécula para bailar con ella',3)),
 F(3,'Mareada','Te agarras a una molécula… y no para de girar, chocar y rebotar. ¡ZAS, BUM, ZAS! Sales del Cuantiscopio tan mareada que ves a tres Abus Juan.',
   'Las moléculas nunca están quietas: cuanto más caliente está algo, más rápido se mueven.','¡BOING!'),
 D(4,'Un estadio vacío','Entras en el átomo de hidrógeno… y está casi vacío. En el centro hay un puntito: el núcleo. Abu Juan dice: «Si el átomo fuera tan grande como un estadio de fútbol, el núcleo sería un granito de arena en el centro». ¿Y el electrón? Tiene que estar por algún sitio.',
   'Los átomos son casi todo espacio vacío. Si quitáramos el vacío de todos los átomos de una persona, cabría en una mota de polvo… ¡aunque pesaría lo mismo!',
   O('Esperar a que el electrón pase dando vueltas, como un planeta alrededor del Sol',5), O('Buscarlo por todo el átomo',6)),
 F(5,'El planeta que no pasa','Esperas y esperas en la «órbita»… pero el electrón nunca pasa por ahí. Chewie se queda dormido. Abu Juan se ríe: «¡Ese dibujo de los libros es muy antiguo!».',
   'En 1913 se dibujaba el átomo como un sistema solar en miniatura. Hoy sabemos que el electrón no da vueltas así: está como repartido en una nube.','¡ZZZ!'),
 D(6,'La nube','El electrón no está en un sitio concreto: es como una nube borrosa alrededor del núcleo. Abu Juan explica: «La nube te dice dónde es más fácil encontrarlo. Pero hasta que no lo mides, no está en un sitio exacto».',
   'A esa nube los científicos la llaman orbital. Donde la nube es más espesa, es más fácil encontrar el electrón.',
   O('Encender el detector del Cuantiscopio para medirlo',7), O('Atraparlo con la mano',8)),
 D(7,'¡Ahí está!','¡BIP! Al medirlo, el electrón aparece en un puntito. «Si lo preparas igual y vuelves a medir, puede salir en otro sitio de la nube», dice Abu Juan. Ahora quieres ver qué pasa si le das energía.',
   'Al medir algo tan pequeño lo cambias. Por eso en el mundo cuántico medir es parte del experimento.',
   O('Iluminarlo con la linterna',9,requiere='linterna',sino=10), O('Dejar que Chewie lo olfatee',10)),
 F(8,'Se escurre','Intentas atraparlo… y se te escurre como una pastilla de jabón. Cuanto más aprietas para saber dónde está, más loco se mueve.',
   'Es el principio de incertidumbre: cuanto mejor sabes dónde está un electrón, peor sabes lo rápido que va. Lo descubrió Werner Heisenberg en 1927.','¡FLUP!'),
 D(9,'El salto cuántico','La luz de la linterna llega en paquetitos llamados fotones. El electrón se come un fotón… ¡y da un salto a un piso más alto! Abu Juan dice: «Los electrones viven en escalones de energía. Nunca pueden quedarse entre dos escalones». Ahora el electrón va a volver a bajar.',
   'A esto se le llama salto cuántico: el electrón pasa de un escalón a otro sin pasar por el medio.',
   O('Bajará despacito, como por un tobogán',11), O('Bajará de golpe, de un salto',12)),
 F(10,'¡ACHÍS!','Chewie acerca el hocico al electrón… y estornuda tan fuerte que el Cuantiscopio sale volando. Fin del viaje, ¡y Abu Juan tiene que limpiar las gafas!',
   'Los electrones no se pueden oler ni tocar: son muchísimo más pequeños que cualquier cosa que tus sentidos puedan notar.','¡ACHÍS!'),
 F(11,'No hay tobogán','Esperas ver al electrón bajar despacito… pero no hay tobogán. ¡PUM! Ya está abajo. Te quedas con la boca abierta.',
   'En el mundo cuántico la energía va en paquetitos: no se puede tener «un poquito» entre dos escalones.','¡PUM!'),
 D(12,'Luz de colores','Al bajar de golpe, el electrón suelta un fotón: ¡un destello de luz de un color! Abu Juan dice: «Cada tipo de átomo tiene sus propios escalones, así que suelta sus propios colores».',
   'Las farolas antiguas de color naranja usan sodio: sus electrones, al bajar de escalón, sueltan luz amarilla-naranja.',
   O('Ir a ver los fuegos artificiales de la Mercè',13), O('Seguir al fotón que acaba de salir',14)),
 F(13,'Fuegos cuánticos','En la playa, los fuegos de la Mercè estallan: rojo, verde, azul. Ahora sabes el secreto: cada color sale de un tipo de átomo distinto cuyos electrones saltan de escalón. ¡PLOP! Te quitas el Cuantiscopio. «¿Lo has entendido?», pregunta Abu Juan. «¡Los colores son saltos cuánticos!», gritas. Chewie aplaude con las patitas.',
   'En los fuegos artificiales, el estroncio da el rojo, el cobre el azul, el bario el verde y el sodio el amarillo.','¡BUM!', tipo='final'),
 D(14,'Las dos rendijas','Sigues al fotón hasta un muro con dos rendijas. Abu Juan dispara electrones, uno a uno, contra el muro. Detrás hay una pantalla que marca dónde llegan. «Si fueran pelotitas, saldrían dos rayas. ¿Qué crees que saldrá?»',
   'Este es uno de los experimentos más famosos de la física: el de la doble rendija.',
   O('Dos rayas, como con pelotitas',15), O('Muchas rayas, como las olas en el agua',22)),
 F(15,'Apuesta perdida','Le apuestas tu postre a Abu Juan… y en la pantalla van apareciendo muchas rayas, ¡no dos! Te quedas sin postre, y Chewie se come tu galleta.',
   'Un electrón solo, a la vez, forma muchas rayas como si fuera una ola que pasa por las dos rendijas. Es de lo más raro del mundo cuántico.','¡ÑAM!'),
 D(16,'Imanes diminutos','Miras dentro del imán con el Cuantiscopio. Abu Juan te lo regala: «En el centro de cada átomo hay protones, y se portan como imanes diminutos. En el hospital usamos eso para hacer fotos de dentro del cuerpo».',
   'Esa propiedad de los protones y los electrones se llama espín. Es como si fueran imanes chiquititos.',
   O('Ir al hospital de la facultad a ver la máquina',17), O('Ir al laboratorio de los experimentos raros',19), obtiene='iman'),
 D(17,'La máquina gigante','En el hospital hay una máquina enorme con forma de donut: la resonancia magnética. Tiene dentro un imán gigantesco. La enfermera pregunta: «¿Llevas algo de metal?». Tienes el imán de la nevera en el bolsillo.',
   'El imán de una resonancia es unas 30.000 veces más fuerte que el imán de la Tierra que mueve las brújulas.',
   O('Entrar con el imán en el bolsillo, si es pequeñito',18), O('Dejar todo lo de metal fuera',20,gasta='iman')),
 F(18,'¡CLONC!','En cuanto entras, ¡CLONC! El imán sale volando de tu bolsillo y se pega a la máquina. La enfermera te mira muy seria. ¡Adiós al viaje!',
   'En la sala de resonancia no puede entrar nada de metal: el imán es tan fuerte que atrae los objetos con muchísima fuerza.','¡CLONC!'),
 D(19,'La caja de Chewie','En el laboratorio hay una caja cerrada. Chewie se mete dentro. Abu Juan cuenta: «Un físico llamado Erwin Schrödinger imaginó un gato en una caja para explicar lo raro que es todo esto». Te da una moneda para que lo entiendas.',
   'Schrödinger inventó su caja en 1935. Era un experimento imaginario: nunca lo hizo de verdad.',
   O('Preguntar: «Si no miro, ¿Chewie está dormido y despierto a la vez?»',24), O('Abrir la caja de golpe gritando «¡SORPRESA!»',25), obtiene='moneda'),
 D(20,'La foto de dentro','Te tumbas en la máquina. El imán gigante pone en fila los imanes diminutos de tu cuerpo. Después, la máquina les manda ondas de radio y escucha cómo responden. Cada parte del cuerpo responde distinto.',
   'La mayoría de los imanes diminutos que usa la resonancia son del hidrógeno, que está en el agua de tu cuerpo.',
   O('Quedarte quieta como una estatua',21), O('Saludar a Chewie con la mano',23)),
 F(21,'¡Foto perfecta!','¡TAC, TAC, TAC! La máquina hace mucho ruido, pero tú no te mueves. En la pantalla aparece una foto de dentro de tu cabeza, sin abrir nada. ¡PLOP! Te quitas el Cuantiscopio. «Esto es física cuántica ayudando a los médicos», dice Abu Juan, orgulloso. Chewie quiere su foto también.',
   'Gracias a la física cuántica existen la resonancia magnética, los láseres y los chips de los móviles.','¡TAC!', tipo='final'),
 D(22,'El muro imposible','¡Correcto! Salen muchas rayas, como olas. Ahora Abu Juan pone un muro de energía. «Una pelota nunca lo atravesaría. Pero los electrones a veces aparecen al otro lado, como si cruzaran un túnel que no existe.»',
   'Se llama efecto túnel. Pasa con cosas diminutas, nunca con cosas grandes como pelotas o personas.',
   O('Probar a atravesar la pared del despacho tú misma',27), O('Lanzar muchos electrones contra el muro',28), O('Hacer girar tu moneda para enseñárselo a Chewie',28,requiere='moneda')),
 D(24,'La moneda que gira','Abu Juan sonríe: «No: con cosas grandes como Chewie no pasa. Schrödinger se lo inventó para mostrar lo raro que sería». Haces girar la moneda sobre la mesa. Mientras gira, no es ni cara ni cruz. «Los electrones se parecen un poquito: pueden estar en una mezcla de estados hasta que los mides.»',
   'A esa mezcla los científicos la llaman superposición. Las monedas son solo una comparación: los electrones son todavía más raros.',
   O('Ver más cosas raras de los electrones',22), O('Parar la moneda con el dedo para ver qué sale',22)),
 F(23,'Foto movida','Levantas la mano para saludar a Chewie… y la foto sale toda borrosa. «¡Otra vez!», dice la enfermera. Y otra vez. Y otra. Al final Chewie se queda dormido en la sala de espera.',
   'Para hacer una resonancia hay que estar muy quieto: si te mueves, la foto sale borrosa.','¡BRRR!'),
 F(25,'¡SORPRESA!','Abres la caja de golpe… y Chewie, que estaba durmiendo tan tranquilo, sale disparado y se esconde en la bata de Abu Juan. No sale de ahí en toda la tarde.',
   'En la caja de Schrödinger lo importante es no mirar. ¡Pero con Chewie, mejor no asustarlo!','¡IIIH!'),
 F(26,'Dentro del móvil','Abu Juan te deja mirar dentro de su móvil con el Cuantiscopio. ¡Millones de electrones cruzan túneles diminutos para guardar tus fotos! ¡PLOP! Te quitas las gafas. «Sin física cuántica no habría móviles ni ordenadores», dice Abu Juan. Tú ya estás pensando en tu próximo viaje.',
   'Las memorias de los móviles y de los USB guardan los datos usando el efecto túnel.','¡BIP!', tipo='final'),
 F(27,'Chichón cuántico','Corres hacia la pared del despacho… ¡BONK! Chichón. Abu Juan te pone hielo y se ríe: «El efecto túnel solo funciona con cosas diminutas».',
   'Una persona tiene tantísimos átomos que la probabilidad de atravesar una pared es tan pequeña que no pasaría nunca, ni esperando más que la edad del universo.','¡BONK!'),
 D(28,'Al otro lado','La mayoría de los electrones rebotan, pero algunos… ¡aparecen al otro lado! Abu Juan dice: «Esto no es magia: pasa todo el rato a nuestro alrededor».',
   'El Sol brilla gracias al efecto túnel: sin él, los núcleos de su interior no se juntarían y no habría luz ni calor.',
   O('Viajar con la imaginación al centro del Sol',29), O('Mirar dentro del móvil de Abu Juan',26)),
 F(29,'El corazón del Sol','Llegas al centro del Sol: ¡qué calor! Los núcleos chocan y algunos se unen gracias al efecto túnel, soltando muchísima energía. Esa luz tardará en salir y llegar a la Tierra… y a tu ventana. ¡PLOP! Te quitas el Cuantiscopio. «Cada rayo de sol que te calienta es física cuántica», dice Abu Juan. Chewie se tumba al sol.',
   'La energía que se produce en el centro del Sol tarda muchos miles de años en llegar a su superficie, y luego solo 8 minutos en llegar a la Tierra.','¡FIUUU!', tipo='final'),
]

# aventura, escena, nivel, pregunta, correcta, incorrecta_1, incorrecta_2
QUIZ = [
 (AID,1,1,'¿De qué está hecho todo lo que existe?','De átomos','De agua','De luz'),
 (AID,2,1,'¿Qué átomos forman una molécula de agua?','Dos de hidrógeno y uno de oxígeno','Dos de oxígeno y uno de hidrógeno','Uno de oro'),
 (AID,4,1,'¿Cómo es un átomo por dentro?','Casi todo vacío','Lleno como una pelota','Lleno de agua'),
 (AID,9,1,'¿Cómo se llaman los paquetitos de luz?','Fotones','Electrones','Moléculas'),
 (AID,20,1,'¿Qué no puede entrar en la sala de resonancia?','Nada de metal','Nada de papel','Nada de ropa'),
 (AID,5,2,'¿Da vueltas el electrón como un planeta?','No, está repartido como una nube','Sí, como la Tierra al Sol','Sí, pero más despacio'),
 (AID,9,2,'¿Qué es un salto cuántico?','Pasar de un escalón de energía a otro sin pasar por el medio','Un salto muy alto en gimnasia','Un electrón que se rompe'),
 (AID,12,2,'¿Por qué cada átomo suelta colores distintos?','Porque cada uno tiene sus propios escalones de energía','Porque están pintados','Porque unos están más calientes'),
 (AID,13,2,'¿Qué da el color rojo en los fuegos artificiales?','El estroncio','El sodio','El cobre'),
 (AID,16,2,'¿Cómo se portan los protones del núcleo?','Como imanes diminutos','Como pelotas de goma','Como pequeñas linternas'),
 (AID,19,2,'¿Qué metió Schrödinger en su caja imaginaria?','Un gato','Un perro','Un hámster'),
 (AID,15,3,'En la doble rendija, ¿qué forman los electrones lanzados uno a uno?','Muchas rayas, como olas','Dos rayas','Un solo punto'),
 (AID,8,3,'Si sabes muy bien dónde está un electrón, ¿qué pasa?','Sabes peor lo rápido que va','Sabes también su color','Se queda quieto'),
 (AID,22,3,'¿Cómo se llama cuando un electrón aparece al otro lado de un muro?','Efecto túnel','Efecto rebote','Efecto espejo'),
 (AID,28,3,'¿Qué brilla gracias al efecto túnel?','El Sol','La Luna','Las luciérnagas'),
 (AID,24,3,'¿Cómo se llama la mezcla de estados de un electrón antes de medirlo?','Superposición','Imaginación','Ecuación'),
]
def fila(e):
    r = dict(aventura_id=AID, num=e['num'], tipo=e['tipo'], titulo=e['titulo'], texto=e['texto'], dato=e['dato'],
             sonido=e['sonido'], obtiene=e['obtiene'], imagen=AID + '_%02d.webp' % e['num'])
    for k in 'abc':
        o = e[k]
        if not o: continue
        txt, dest, x = o
        r['opcion_' + k] = txt; r['destino_' + k] = dest
        for f in ('requiere', 'sino', 'obtiene', 'gasta'):
            if f in x: r[f + '_' + k] = x[f]
    return r
FILAS = [fila(e) for e in ESC]
OBJ = [dict(aventura_id=AID, id=o[0], nombre=o[1], emoji=o[2], descripcion=o[3], dato=o[4]) for o in OBJETOS]

def check():
    E = {r['num']: r for r in FILAS}; ids = {o[0] for o in OBJETOS}
    for r in FILAS:
        for k in 'abc':
            for f in ('destino_', 'sino_'):
                d = r.get(f + k)
                if d: assert d in E, (r['num'], f + k, d)
            for f in ('requiere_', 'obtiene_', 'gasta_'):
                for it in filter(None, str(r.get(f + k, '')).split(',')): assert it in ids, (r['num'], it)
        for it in filter(None, r['obtiene'].split(',')): assert it in ids
    from collections import deque
    start = (1, frozenset()); seen = {start}; q = deque([start]); alc = set()
    while q:
        n, inv = q.popleft(); alc.add(n); e = E[n]
        inv = inv | set(filter(None, e['obtiene'].split(',')))
        if e['tipo'] != 'decision': continue
        for k in 'abc':
            if not e.get('opcion_' + k): continue
            req = set(filter(None, str(e.get('requiere_' + k, '')).split(',')))
            if k == 'c' and not req <= inv: continue
            if req and not req <= inv: nxt = (e['sino_' + k], frozenset(inv))
            else:
                ni = (inv - set(filter(None, str(e.get('gasta_' + k, '')).split(',')))) | set(filter(None, str(e.get('obtiene_' + k, '')).split(',')))
                nxt = (e['destino_' + k], frozenset(ni))
            if nxt not in seen: seen.add(nxt); q.append(nxt)
    assert not (set(E) - alc), set(E) - alc
    print('escenas', len(E), 'fin', sum(r['tipo'] == 'fin' for r in FILAS), 'final', sum(r['tipo'] == 'final' for r in FILAS), 'quiz', len(QUIZ))

def gen_js():
    return '\n'.join([
      'const ' + PRE + '_AVENTURA = ' + json.dumps(AVENTURA, ensure_ascii=False) + ';',
      'const ' + PRE + '_OBJETOS = ' + json.dumps(OBJ, ensure_ascii=False) + ';',
      'const ' + PRE + '_ESCENAS = ' + json.dumps(FILAS, ensure_ascii=False) + ';',
      'const ' + PRE + '_QUIZ = ' + json.dumps(QUIZ, ensure_ascii=False) + ';'])

if __name__ == '__main__':
    check()
    json.dump(dict(aventura=AVENTURA, objetos=OBJ, escenas=FILAS,
                   quiz=[dict(aventura_id=q[0], escena=q[1], nivel=q[2], pregunta=q[3], correcta=q[4], incorrecta_1=q[5], incorrecta_2=q[6]) for q in QUIZ]),
              open('/home/claude/gen/' + AID + '.json', 'w'), ensure_ascii=False)
