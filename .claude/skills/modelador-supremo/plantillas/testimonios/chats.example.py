# -*- coding: utf-8 -*-
"""Las 7 conversaciones de la prueba social. Copiar a chats.py y reescribir.

ANTES: la regla única de SKILL.md, Fase 5 («Testimonios y urgencia»): mensajes reales con permiso;
redactarlos es decisión y responsabilidad de quien lanza, y el asistente no lo hace sin su OK.

Reglas de forma (metodo/copy-de-landing.md §10):
  · Cada chat mata UNA objeción distinta. La lista de objeciones sale del pliego de la
    autopsia y de los bonos.
  · Peloteo: la clienta escribe, la marca responde (tercer valor "yo"), la clienta cierra.
  · Errores de teléfono a propósito: minúscula al empezar, apóstrofos comidos, un emoji suelto.
  · Por CONJUNTO: hora de barra distinta en cada una, arranque distinto (pregunta pre-compra,
    elogio espontáneo, desahogo, «¿se acuerda de…?»), largo distinto (3, 4 o 5 mensajes).
  · Registro del avatar: si son colegas se tutean; si es la marca al comprador, el de la landing.
  · Nombres y apellidos locales del mercado. Avatares: fotos de gente común en assets_chat/
    (avatar1.png …); si faltan, sale un círculo con la inicial.

Formato de cada mensaje: (texto, hora) del cliente · (texto, hora, "yo") de la marca.
"""

CHATS = [
    # ------------------------------------------------ 1 · resultado concreto al mes
    dict(
        avatar="avatar1.png", nombre="Lucía Ferreira", estado="últ. vez hoy a las 11:35",
        hora="11:38", bateria="45 %",
        mensajes=[
            ("Buen día, le escribo después de más o menos un mes usándolo", "11:35"),
            ("quise esperar antes de opinar, para ser honesta", "11:36"),
            ("tengo que decir que aguanta muy bien, lo llevo a todos lados y [el resultado concreto]", "11:37"),
            ("Qué bueno, Lucía. ¿Cuál fue la parte que más te sirvió?", "11:37", "yo"),
            ("la [pieza]. Lo único malo es que ahora ya quiero una segunda parte 😄", "11:38"),
        ],
    ),
    # ------------------------------------------------ 2 · «no encaja con mi forma de trabajar»
    dict(
        avatar="avatar2.png", nombre="Martín Souza", estado="últ. vez hoy a las 9:12",
        hora="9:14", bateria="",
        mensajes=[
            ("Hola, escribo porque quería dejarles una opinión", "9:10"),
            ("al principio estaba medio escéptico, esperaba lo de siempre: otro pdf lleno de teoría", "9:11"),
            ("resulta que es práctico de punta a punta, lo abro y lo uso sin preparar nada", "9:12"),
            ("[la objeción, con sus palabras] y encaja perfecto", "9:13"),
            ("en serio, chapeau. valió cada centavo 👍", "9:14"),
        ],
    ),
    # ------------------------------------------------ 3 · el clic emocional
    dict(
        avatar="avatar3.png", nombre="Carla Domínguez", estado="en línea",
        hora="21:47", bateria="78 %",
        mensajes=[
            ("Buenas noches, perdón que escriba un sábado 😅 pero tenía que ser en caliente", "21:45"),
            ("[la escena concreta donde el producto hizo algo que nunca había pasado]", "21:46"),
            ("Nos alegra muchísimo, Carla. Eso es exactamente para lo que está pensado.", "21:46", "yo"),
            ("muchas gracias de verdad, jamás pensé que algo tan simple moviera tanto ❤️", "21:47"),
        ],
    ),
    # ------------------------------------------------ 4 · «no tengo tiempo»
    dict(
        avatar="avatar4.png", nombre="Sofía Ledesma", estado="últ. vez hoy a las 8:02",
        hora="8:05", bateria="92 %",
        mensajes=[
            ("una consulta antes de comprar: cuánto tiempo lleva ponerlo en marcha?", "7:58"),
            ("Menos de diez minutos. Lo abrís y ya está armado; vos solo [la acción mínima].", "8:00", "yo"),
            ("ok compré. y era verdad, lo dejé andando en el desayuno", "8:05"),
        ],
    ),
    # ------------------------------------------------ 5 · el precio
    dict(
        avatar="avatar5.png", nombre="Diego Alarcón", estado="últ. vez ayer a las 23:10",
        hora="19:22", bateria="31 %",
        mensajes=[
            ("dudé por el precio, pensé que por eso iba a ser algo chico", "19:18"),
            ("y es más completo que [la alternativa cara] que pagué el año pasado", "19:19"),
            ("lo único que cambiaría es [una pega menor y creíble]", "19:20"),
            ("Tomamos nota, Diego. Gracias por decirlo.", "19:21", "yo"),
            ("de nada. lo recomendé a dos colegas ya", "19:22"),
        ],
    ),
    # ------------------------------------------------ 6 · «no me llevo con la tecnología»
    dict(
        avatar="avatar6.png", nombre="Rosa Benítez", estado="últ. vez hoy a las 16:40",
        hora="16:44", bateria="",
        mensajes=[
            ("Hola, yo soy bastante negada con la tecnologia asi que tenia miedo", "16:40"),
            ("pero segui el video corto y no tuve que tocar nada raro", "16:41"),
            ("desde el celular anda perfecto, es lo que uso siempre", "16:43"),
            ("gracias por hacerlo tan facil 🙏", "16:44"),
        ],
    ),
    # ------------------------------------------------ 7 · «¿y después?»
    dict(
        avatar="avatar7.png", nombre="Tomás Villar", estado="en línea",
        hora="13:05", bateria="64 %",
        mensajes=[
            ("se acuerda que le pregunté qué pasaba cuando terminara? bueno ya terminé", "13:01"),
            ("Me acuerdo. ¿Y?", "13:02", "yo"),
            ("[el resultado al final del recorrido, con número]. el [bono 3] fue clave para no aflojar", "13:04"),
            ("así que gracias. ahora sigo solo 💪", "13:05"),
        ],
    ),
]
