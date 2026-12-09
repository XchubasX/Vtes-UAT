"""Link de mapa de eventos presenciales: solo Google Maps; un link malo no daña la invitación por WhatsApp."""
from urllib.parse import unquote
from herramientas import armar_pagina, url_archivo, nuevo_contexto, ahora_ms, iso, DIA

TITULO = 'Link de mapa y WhatsApp (presenciales)'
BUSQUEDA = ('https://www.google.com/search?q=darkwing+boardgames&rlz=1C1ONGR_enMX1046MX1046&oq=dark&gs_lcrp=EgZjaHJvbWUqCQgAECMYJxjjAjIJCAAQIxgnGOMCMg8IARAuGCcYrwEYxwEYjgUyCggCEC4YsQMYgAQyCggDEC4YsQMYgAQyCggEEC4YsQMYgAQyBggFEEUYPDIGCAYQRRg8MgYIBxBFGDzSAQgxNDc4ajBqNKgCALACAQ&sourceid=chrome&source=chrome.ob&ie=UTF-8')
CORTO = 'https://maps.app.goo.gl/AbC123xyz'


def evento(nombre, mapa, i):
    t = ahora_ms() + i * DIA
    return {'type': 'custom_table', 'name': nombre, 'utcTime': iso(t), 'utcMs': t, 'modality': 'presencial',
            'originTz': 'America/Mexico_City', 'venue': 'Darkwing Boardgames', 'city': 'CDMX', 'country': 'México',
            'mapsLink': mapa, 'ownerUid': 'uidO', 'signups': {'uidO': {'uid': 'uidO', 'nick': 'Org', 'at': 1}}}


def correr(nav, r):
    seed = {'vtes_records': {'e1': evento('Con link de Maps', CORTO, 1), 'e2': evento('Con búsqueda de Google', BUSQUEDA, 2),
                             'e3': evento('Sin mapa', '', 3)}, 'stats': {}}
    ruta = armar_pagina('index.html', seed, 'mapa_whatsapp.html')
    ctx = nuevo_contexto(nav, viewport={'width': 390, 'height': 844}); pg = ctx.new_page()
    err = r.errores_de_pagina(pg, 'sin errores de JavaScript (mapa y WhatsApp)')
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(600)
    pg.evaluate("setTableModality('presencial')"); pg.wait_for_timeout(300)

    # ---- Qué links se aceptan ----
    ok = ['https://maps.app.goo.gl/AbC123', 'https://goo.gl/maps/AbC123', 'https://www.google.com/maps/place/Darkwing',
          'https://google.com/maps?q=dragon', 'https://maps.google.com/?q=dragon', 'https://www.google.com.mx/maps/place/X',
          'https://share.google/AbC123xyz', 'https://g.co/kgs/AbC123', 'https://g.page/darkwing']
    mal = [BUSQUEDA, 'https://www.google.com/search?q=darkwing', 'http://maps.app.goo.gl/AbC123', 'https://ejemplo.com/maps', 'https://share.google.evil.com/x', 'https://g.co/otra/AbC',
           'https://maps.google.com.evil.com/x', 'texto cualquiera', '', 'https://maps.app.goo.gl/' + 'a' * 300]
    val = lambda u: pg.evaluate('(u) => isGoogleMapsUrl(u)', u)
    r.caso('acepta links de Google Maps y los cortos del botón Compartir (maps.app.goo.gl, share.google, g.co/kgs, g.page)', all(val(u) for u in ok), [u for u in ok if not val(u)])
    r.caso('rechaza búsquedas de Google, http, otros sitios, texto, vacío y links de más de 300 caracteres', not any(val(u) for u in mal), [u for u in mal if val(u)])

    # ---- Mensaje de WhatsApp ----
    pg.evaluate("window.__abierto = null; window.open = (u) => { window.__abierto = u; return null; };")
    mensaje = lambda i: (pg.evaluate(f"shareTableInvitation('{i}')"), unquote(pg.evaluate('window.__abierto').split('text=', 1)[1]))[1]
    m1, m2, m3 = mensaje('e1'), mensaje('e2'), mensaje('e3')
    r.caso('con link de Maps: la invitación lo incluye', CORTO in m1 and 'Darkwing Boardgames' in m1, m1)
    r.caso('con búsqueda de Google: la invitación sale completa pero sin ese link', 'Darkwing Boardgames' in m2 and 'Únete a este evento' in m2 and 'google.com/search' not in m2 and 'Ubicación' not in m2, m2)
    r.caso('sin mapa: la invitación sale completa', 'Únete a este evento' in m3 and 'Ubicación' not in m3)

    # ---- Tarjeta y calendario ----
    t1, t2 = pg.inner_text('#card-custom-e1'), pg.inner_text('#card-custom-e2')
    r.caso('tarjeta con link de Maps: muestra "Ver mapa"', 'Ver mapa' in t1)
    r.caso('tarjeta con búsqueda: dice "Link de mapa no válido" y no enlaza a Google', 'Link de mapa no válido' in t2 and 'google.com/search' not in pg.inner_html('#card-custom-e2'))
    cal = pg.evaluate("(() => buildCalendarEvent(currentGlobalData.find(x => x.id === 'e2')).details)()")
    r.caso('calendario: no incluye el link malo', 'google.com/search' not in cal, cal)

    # ---- Editar link (organizador) ----
    pg.evaluate("window.__setUser({uid:'uidO', displayName:'Org'})"); pg.wait_for_timeout(300)
    pg.click('#card-custom-e2 >> text=Editar link'); pg.wait_for_timeout(300)
    campo = pg.query_selector('input[type=url], dialog input, .modal input, input:visible')
    campo.fill(BUSQUEDA); pg.keyboard.press('Enter'); pg.wait_for_timeout(300)
    r.caso('editar con una búsqueda de Google: se rechaza con la explicación de Compartir', 'Compartir' in pg.inner_text('body') and 'maps.app.goo.gl' in pg.inner_text('body'))
    err.revisar(); ctx.close()
