"""Succubus Club: enlace automático a la sala (computadora y celular), solo para anotados."""
from herramientas import armar_pagina, url_archivo, nuevo_contexto, ahora_ms, iso, DIA

TITULO = 'Succubus Club: enlace a la sala'
URL = 'https://succubus-club.net/join/Jueves-de-Sangre-Atico'
CELULAR = ('Mozilla/5.0 (Linux; Android 16; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) '
           'Chrome/157.0 Mobile Safari/537.36')


def mesa(nombre, platform, i, **extra):
    t = ahora_ms() + i * DIA
    return {'type': 'custom_table', 'name': nombre, 'utcTime': iso(t), 'utcMs': t, 'modality': 'virtual',
            'platform': platform, 'ownerUid': 'uidO',
            'signups': {'uidO': {'uid': 'uidO', 'nick': 'Org', 'at': 1}, 'uidA': {'uid': 'uidA', 'nick': 'Ana', 'at': 2}}, **extra}


def correr(nav, r):
    seed = {'vtes_records': {
        's1': mesa("Jueves de Sangre: Ático", 'Succubus Club', 1, gamePassword='secreto'),
        's2': mesa('Sin clave', 'Succubus Club', 2),
        's3': mesa('!!!', 'Succubus Club', 3),
        'l1': mesa('Mesa Lackey', 'Lackey', 4)}, 'stats': {}}
    ruta = armar_pagina('index.html', seed, 'succubus.html')

    # ---- Computadora ----
    ctx = nuevo_contexto(nav, viewport={'width': 1280, 'height': 900}); pg = ctx.new_page()
    err = r.errores_de_pagina(pg, 'sin errores de JavaScript (Succubus, computadora)')
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(600)
    card = lambda i: pg.inner_text(f'#card-custom-{i}')
    boton = lambda i: pg.query_selector(f'#card-custom-{i} >> text=Jugar en Succubus Club')
    pg.evaluate("window.__setUser(null)"); pg.wait_for_timeout(300)
    r.caso('sin sesión: no hay botón y se explica que aparece al anotarse', boton('s1') is None and 'quienes se anotan' in card('s1'))
    r.caso('sin sesión: el enlace no está en la tarjeta', 'succubus-club.net' not in pg.inner_html('#card-custom-s1'))
    pg.evaluate("window.__setUser({uid:'uidX', displayName:'X'})"); pg.wait_for_timeout(300)
    r.caso('con sesión sin anotarse: tampoco hay botón', boton('s1') is None)
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(300)
    b = boton('s1')
    r.caso('anotado: botón "Jugar en Succubus Club" con el nombre de la mesa sin acentos ni signos', b is not None and b.get_attribute('href') == URL, b and b.get_attribute('href'))
    r.caso('el botón abre en otra pestaña y sin acceso a Elysium', b is not None and b.get_attribute('target') == '_blank' and 'noopener' in b.get_attribute('rel'))
    r.caso('se muestra el nombre de la sala', 'Jueves de Sangre Atico' in card('s1'))
    r.caso('se explica que el primero crea la sala', 'El primero en llegar crea la sala' in card('s1'))
    r.caso('con contraseña: pide usar la misma en Succubus y la contraseña sigue', 'misma contraseña' in card('s1') and 'Contraseña' in card('s1'))
    r.caso('sin contraseña: no aparece ese aviso', 'misma contraseña' not in card('s2'))
    r.caso('nombre sin letras ni números: no se ofrece botón', boton('s3') is None and 'Sala' not in card('s3'))
    r.caso('las mesas de LackeyCCG no cambian', boton('l1') is None and 'Sala' not in card('l1') and 'quienes se anotan' not in card('l1'))
    ev = pg.evaluate("(() => buildCalendarEvent(currentGlobalData.find(x => x.id === 's1')).details)()")
    r.caso('el calendario no lleva el enlace de la sala', 'succubus-club.net' not in ev, ev)
    pg.evaluate("window.__setUser({uid:'uidO', displayName:'Org'})"); pg.wait_for_timeout(300)
    r.caso('el organizador ve el botón', boton('s1') is not None)
    err.revisar(); ctx.close()

    # ---- Celular ----
    ctx = nuevo_contexto(nav, viewport={'width': 390, 'height': 844}, user_agent=CELULAR, has_touch=True, is_mobile=True); pg = ctx.new_page()
    err = r.errores_de_pagina(pg, 'sin errores de JavaScript (Succubus, celular)')
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(600)
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(300)
    texto = pg.inner_text('#card-custom-s1')
    r.caso('celular: dice "Se juega desde computadora" y no hay botón de jugar', 'Se juega desde computadora' in texto and 'Jugar en Succubus Club' not in texto, texto)
    pg.evaluate("""window.__copiado = null; window.__compartido = null;
        Object.defineProperty(navigator, 'clipboard', {value: {writeText: async (u) => { window.__copiado = u; }}, configurable: true});
        Object.defineProperty(navigator, 'share', {value: async (d) => { window.__compartido = d.url; }, configurable: true});""")
    pg.click('#card-custom-s1 >> text=Copiar enlace'); pg.wait_for_timeout(150)
    r.caso('celular: "Copiar enlace" copia el enlace de la sala', pg.evaluate('window.__copiado') == URL, pg.evaluate('window.__copiado'))
    pg.click('#card-custom-s1 >> text=Compartir enlace'); pg.wait_for_timeout(150)
    r.caso('celular: "Compartir enlace" comparte el mismo enlace', pg.evaluate('window.__compartido') == URL, pg.evaluate('window.__compartido'))
    r.caso('celular: la página no se desplaza a lo ancho', pg.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1'))
    err.revisar(); ctx.close()
