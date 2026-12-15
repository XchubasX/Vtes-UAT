"""El juez está desactivado (14 dic 2026): la portada ya no muestra su botón y Ligas queda sola."""
from herramientas import armar_pagina, url_archivo, nuevo_contexto

TITULO = 'Sin botón «Juez de reglas» (juez desactivado)'


def correr(nav, r):
    ctx = nuevo_contexto(nav, viewport={'width': 390, 'height': 844})
    pg = ctx.new_page(); err = r.errores_de_pagina(pg, 'sin errores de JavaScript (portada sin juez)')
    pg.goto(url_archivo(armar_pagina('index.html', {'vtes_records': {}, 'stats': {}}, 'juez.html'))); pg.wait_for_timeout(400)
    r.caso('no hay botón del juez', pg.locator('#tarjetaJuez').count() == 0)
    r.caso('ningún enlace lleva al juez', pg.locator('a[href*="juez.eternalschedule.com"]').count() == 0)
    r.caso('el botón de Ligas sigue visible', pg.is_visible('#tarjetaLigas'))
    sobra = pg.evaluate('document.documentElement.scrollWidth - window.innerWidth')
    r.caso('nada se sale de la pantalla (390 px)', sobra <= 1, sobra)
    err.revisar()
    ctx.close()
