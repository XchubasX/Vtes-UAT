"""Meia Lua como plataforma: formulario, tarjetas, enlace de invitación solo para anotados, WhatsApp y calendario."""
from urllib.parse import unquote
from herramientas import armar_pagina, url_archivo, nuevo_contexto, ahora_ms, iso, DIA

TITULO = 'Meia Lua como plataforma'

ENLACE = 'https://meialua.app.br/mesa?m=abc1234'
ENLACE_NUEVO = 'https://meialua.app.br/mesa?m=zzz9999'


def correr(nav, r):
    t1, t2, t3 = ahora_ms() + DIA, ahora_ms() + 2 * DIA, ahora_ms() + 3 * DIA
    seed = {'vtes_records': {
        'm1': {'type': 'custom_table', 'name': 'Casual de Meia Lua', 'utcTime': iso(t1), 'utcMs': t1, 'modality': 'virtual',
               'platform': 'Meia Lua', 'tipoMesa': 'casual', 'discord': 'vtes.gg/mx', 'ownerUid': 'uidO',
               'signups': {'uidO': {'uid': 'uidO', 'nick': 'Org', 'at': 1}}},
        'm2': {'type': 'custom_table', 'name': 'Jyhad privada', 'utcTime': iso(t2), 'utcMs': t2, 'modality': 'virtual',
               'platform': 'Meia Lua', 'tipoMesa': 'jyhad', 'enlaceMesa': ENLACE, 'discord': 'vtes.gg/mx', 'ownerUid': 'uidO',
               'signups': {'uidO': {'uid': 'uidO', 'nick': 'Org', 'at': 1}, 'uidA': {'uid': 'uidA', 'nick': 'Ana', 'at': 2}}},
        'l1': {'type': 'custom_table', 'name': 'Mesa de Lackey', 'utcTime': iso(t3), 'utcMs': t3, 'modality': 'virtual',
               'platform': 'Lackey', 'format': 'v5', 'discord': 'vtes.gg/lackey', 'gamePassword': 'secreto', 'ownerUid': 'uidO',
               'signups': {'uidO': {'uid': 'uidO', 'nick': 'Org', 'at': 1}}}},
        'stats': {}}
    ruta = armar_pagina('index.html', seed, 'meialua.html')
    ctx = nuevo_contexto(nav, viewport={'width': 390, 'height': 844}); pg = ctx.new_page()
    err = r.errores_de_pagina(pg, 'sin errores de JavaScript (Meia Lua)')
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(300)

    # ---- Quien solo mira (sin sesión) ----
    m1, m2, l1 = pg.inner_text('#card-custom-m1'), pg.inner_text('#card-custom-m2'), pg.inner_text('#card-custom-l1')
    r.caso('la plataforma se llama "Meia Lua", no "Succubus Club"', 'Meia Lua · Casual' in m1 and 'Succubus' not in m1 and 'Succubus' not in m2, m1[:200])
    r.caso('Jyhad dice "Jyhad (puntúa)" en la línea de datos', 'Meia Lua · Jyhad (puntúa)' in m2, m2[:200])
    r.caso('Meia Lua: sin formato ni contraseña de partida', 'Contraseña' not in m1 and 'Contraseña' not in m2 and 'V5' not in m1 and 'Standard' not in m1)
    r.caso('Meia Lua: Discord se queda, visible para todos', 'vtes.gg/mx' in m1 and 'vtes.gg/mx' in m2)
    r.caso('pública sin enlace: invita a buscarla en el lobby', 'Búscala en el lobby' in m1 and 'Ir al lobby de Meia Lua' in m1)
    r.caso('el lobby abre en otra pestaña y sin pasar datos',
           pg.get_attribute('#card-custom-m1 a[href="https://meialua.app.br/lobby"]', 'target') == '_blank'
           and 'noopener' in pg.get_attribute('#card-custom-m1 a[href="https://meialua.app.br/lobby"]', 'rel'))
    r.caso('privada con enlace: quien mira ve el aviso, no el enlace', 'lo ven quienes se anotan' in m2 and 'Abrir mesa en Meia Lua' not in m2)
    r.caso('el enlace de invitación no aparece en la página de quien mira', 'abc1234' not in pg.inner_html('#card-custom-m2'))
    r.caso('Lackey sigue igual: LackeyCCG · V5, Discord y contraseña', 'LackeyCCG · V5' in l1 and 'Contraseña' in l1 and 'vtes.gg/lackey' in l1)
    r.caso('el enlace de invitación tampoco sale en la tarjeta de otra mesa', 'abc1234' not in pg.inner_html('#card-custom-m1') and 'abc1234' not in pg.inner_html('#card-custom-l1'))

    # ---- Cuenta que no está anotada ----
    pg.evaluate("window.__setUser({uid:'uidZ', displayName:'Zeta'})"); pg.wait_for_timeout(300)
    r.caso('una cuenta que no está anotada tampoco ve el enlace', 'abc1234' not in pg.inner_html('#card-custom-m2') and 'lo ven quienes se anotan' in pg.inner_text('#card-custom-m2'))
    r.caso('quien no es organizador no ve "Agregar" ni "Editar" enlace', 'Agregar enlace' not in pg.inner_text('#card-custom-m1') and 'Editar enlace' not in pg.inner_text('#card-custom-m2'))

    # ---- Cuenta anotada ----
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(300)
    m2 = pg.inner_text('#card-custom-m2')
    r.caso('quien está anotado ve "Abrir mesa en Meia Lua"', 'Abrir mesa en Meia Lua' in m2 and 'Entra con el enlace de invitación' in m2, m2[:300])
    boton = pg.query_selector('#card-custom-m2 a[href^="https://meialua.app.br/mesa?m="]')
    r.caso('el botón lleva al enlace de la mesa y abre en otra pestaña',
           boton is not None and boton.get_attribute('href') == ENLACE and boton.get_attribute('target') == '_blank' and 'noopener' in boton.get_attribute('rel'))

    # WhatsApp y calendario nunca llevan el enlace de invitación
    pg.evaluate("window.__abierto = null; window.open = (u) => { window.__abierto = u; }")
    pg.click('#invitar-boton-m2'); pg.click('#invitar-m2 >> text=Mensaje por WhatsApp'); pg.wait_for_timeout(150)
    abierto = pg.evaluate("window.__abierto") or ''
    texto = unquote(abierto.split('text=', 1)[1]) if 'text=' in abierto else ''
    r.caso('WhatsApp dice "Meia Lua · Jyhad (puntúa)" y el enlace directo a la mesa de Elysium', 'Meia Lua · Jyhad (puntúa)' in texto and '#mesa-m2' in texto, texto[:200])
    r.caso('WhatsApp no lleva el enlace de invitación de Meia Lua', 'meialua.app.br' not in texto and 'abc1234' not in texto, texto)
    ev = pg.evaluate("(() => { const e = buildCalendarEvent(currentGlobalData.find(x => x.id === 'm2')); return {details: e.details, location: e.location}; })()")
    r.caso('el calendario dice la plataforma y el tipo', 'Plataforma: Meia Lua · Jyhad (puntúa)' in ev['details'] and ev['location'] == 'Meia Lua', ev)
    r.caso('el calendario no lleva el enlace de invitación', 'meialua.app.br' not in ev['details'] and 'abc1234' not in ev['details'], ev['details'])

    # ---- Organizador: editar el enlace ----
    pg.evaluate("window.__setUser({uid:'uidO', displayName:'Org'})"); pg.wait_for_timeout(300)
    m1, m2 = pg.inner_text('#card-custom-m1'), pg.inner_text('#card-custom-m2')
    r.caso('el organizador ve el enlace y "Editar enlace de invitación"', 'Abrir mesa en Meia Lua' in m2 and 'Editar enlace de invitación' in m2)
    r.caso('sin enlace, el organizador ve "Agregar enlace de invitación"', 'Agregar enlace de invitación' in m1)
    pg.click('#card-custom-m2 >> text=Editar enlace de invitación'); pg.wait_for_timeout(200)
    pg.fill('#uiDialogInput', 'https://example.com/mesa?m=abc1234'); pg.click('#uiDialogConfirm'); pg.wait_for_timeout(150)
    r.caso('un enlace que no es de Meia Lua se rechaza dentro de la ventana', pg.is_visible('#uiDialogError') and 'meialua.app.br/mesa?m=' in pg.inner_text('#uiDialogError'))
    pg.fill('#uiDialogInput', ENLACE_NUEVO); pg.click('#uiDialogConfirm'); pg.wait_for_timeout(300)
    r.caso('un enlace de Meia Lua válido se guarda', pg.evaluate('window.__store()')['vtes_records']['m2'].get('enlaceMesa') == ENLACE_NUEVO)
    pg.click('#card-custom-m2 >> text=Editar enlace de invitación'); pg.wait_for_timeout(200)
    pg.fill('#uiDialogInput', ''); pg.click('#uiDialogConfirm'); pg.wait_for_timeout(300)
    r.caso('dejarlo vacío quita el enlace (no guarda texto vacío)', 'enlaceMesa' not in pg.evaluate('window.__store()')['vtes_records']['m2'])
    pg.click('#card-custom-m1 >> text=Agregar enlace de invitación'); pg.wait_for_timeout(200)
    pg.fill('#uiDialogInput', ENLACE); pg.click('#uiDialogConfirm'); pg.wait_for_timeout(300)
    r.caso('también se puede agregar a una mesa que no lo tenía', pg.evaluate('window.__store()')['vtes_records']['m1'].get('enlaceMesa') == ENLACE)

    # ---- Formulario ----
    pg.click('#openCreateFormBtn'); pg.wait_for_timeout(150)
    r.caso('la lista de plataformas incluye Meia Lua', 'Meia Lua' in pg.eval_on_selector_all('#tablePlatform option', 'os => os.map(o => o.textContent)'))
    r.caso('con LackeyCCG: formato y contraseña visibles, campos de Meia Lua escondidos',
           pg.is_visible('#tableFormatWrap') and pg.is_visible('#tablePasswordWrap') and not pg.is_visible('#meiaLuaFields'))
    pg.select_option('#tablePlatform', 'Meia Lua'); pg.wait_for_timeout(100)
    r.caso('con Meia Lua: tipo y acceso visibles; formato y contraseña escondidos',
           pg.is_visible('#meiaLuaFields') and not pg.is_visible('#tableFormatWrap') and not pg.is_visible('#tablePasswordWrap'))
    r.caso('con Meia Lua: Discord sigue disponible', pg.is_visible('#tableDiscord'))
    r.caso('el tipo empieza en Casual y el acceso en Pública, sin campo de enlace', pg.is_checked('#tableTipoCasual') and pg.is_checked('#tableAccesoPublica') and not pg.is_visible('#tableMeiaLinkWrap'))
    pg.check('#tableAccesoPrivada'); pg.wait_for_timeout(100)
    r.caso('al elegir Privada aparece el campo del enlace', pg.is_visible('#tableMeiaLinkWrap'))
    pg.check('#tableAccesoPublica'); pg.wait_for_timeout(100)
    r.caso('al volver a Pública se esconde', not pg.is_visible('#tableMeiaLinkWrap'))

    def llenar(nombre):
        pg.fill('#tableName', nombre)
        pg.evaluate("document.getElementById('tableDateTime').value = '2031-03-10 20:00'")
        pg.fill('#tableCreator', 'Org')

    llenar('Jyhad nueva'); pg.check('#tableTipoJyhad'); pg.check('#tableAccesoPrivada'); pg.fill('#tableDiscord', 'vtes.gg/nueva')
    pg.fill('#tableMeiaLink', 'https://example.com/mesa?m=abc1234'); pg.click('#createTableBtn'); pg.wait_for_timeout(300)
    r.caso('crear con un enlace que no es de Meia Lua muestra el error y no crea la mesa',
           pg.is_visible('#tableMeiaLinkError') and not any(v.get('name') == 'Jyhad nueva' for v in pg.evaluate('window.__store()')['vtes_records'].values()))
    pg.fill('#tableMeiaLink', ENLACE_NUEVO); pg.click('#createTableBtn'); pg.wait_for_timeout(300)
    nuevas = [v for v in pg.evaluate('window.__store()')['vtes_records'].values() if v.get('name') == 'Jyhad nueva']
    rec = nuevas[0] if nuevas else {}
    r.caso('crear Jyhad privada guarda plataforma, tipo, enlace y Discord',
           len(nuevas) == 1 and rec.get('platform') == 'Meia Lua' and rec.get('tipoMesa') == 'jyhad' and rec.get('enlaceMesa') == ENLACE_NUEVO and rec.get('discord') == 'vtes.gg/nueva', rec)
    r.caso('con Meia Lua no se guardan formato ni contraseña de partida', 'format' not in rec and 'gamePassword' not in rec, rec)
    log = pg.evaluate('window.__store()').get('stats', {}).get('tablesLog', {})
    r.caso('la ficha de estadísticas no lleva el enlace ni formato', all('enlaceMesa' not in v and 'format' not in v for v in log.values()), log)
    if nuevas:
        r.caso('la ventana "Mesa creada" nombra la plataforma Meia Lua', 'Meia Lua' in pg.inner_text('#createdModalWhen'), pg.inner_text('#createdModalWhen'))
        pg.click('#createdModal button'); pg.wait_for_timeout(300)

    pg.click('#openCreateFormBtn'); pg.wait_for_timeout(200)
    r.caso('al volver a abrir el formulario queda Meia Lua, Casual y Pública, sin enlace',
           pg.input_value('#tablePlatform') == 'Meia Lua' and pg.is_checked('#tableTipoCasual') and pg.is_checked('#tableAccesoPublica') and not pg.is_visible('#tableMeiaLinkWrap') and pg.input_value('#tableMeiaLink') == '')
    llenar('Casual nueva'); pg.click('#createTableBtn'); pg.wait_for_timeout(300)
    nuevas = [v for v in pg.evaluate('window.__store()')['vtes_records'].values() if v.get('name') == 'Casual nueva']
    rec = nuevas[0] if nuevas else {}
    r.caso('crear Casual pública guarda tipo casual y ningún enlace', len(nuevas) == 1 and rec.get('tipoMesa') == 'casual' and 'enlaceMesa' not in rec, rec)
    if nuevas:
        pg.click('#createdModal button'); pg.wait_for_timeout(300)

    # Privada sin escribir enlace: se crea igual (el enlace es opcional)
    pg.click('#openCreateFormBtn'); pg.wait_for_timeout(150)
    llenar('Privada sin enlace'); pg.check('#tableAccesoPrivada'); pg.click('#createTableBtn'); pg.wait_for_timeout(300)
    nuevas = [v for v in pg.evaluate('window.__store()')['vtes_records'].values() if v.get('name') == 'Privada sin enlace']
    r.caso('el enlace es opcional: se puede crear sin él', len(nuevas) == 1 and 'enlaceMesa' not in nuevas[0], nuevas)
    if nuevas:
        pg.click('#createdModal button'); pg.wait_for_timeout(300)

    # Otras plataformas siguen guardando formato y contraseña
    pg.click('#openCreateFormBtn'); pg.wait_for_timeout(150)
    pg.select_option('#tablePlatform', 'Lackey'); pg.wait_for_timeout(100)
    r.caso('al volver a LackeyCCG reaparecen formato y contraseña', pg.is_visible('#tableFormatWrap') and pg.is_visible('#tablePasswordWrap') and not pg.is_visible('#meiaLuaFields'))
    llenar('Lackey nueva'); pg.select_option('#tableFormat', 'v5'); pg.fill('#tableGamePassword', 'clave1'); pg.click('#createTableBtn'); pg.wait_for_timeout(300)
    nuevas = [v for v in pg.evaluate('window.__store()')['vtes_records'].values() if v.get('name') == 'Lackey nueva']
    rec = nuevas[0] if nuevas else {}
    r.caso('crear con Lackey guarda formato y contraseña, y nada de Meia Lua',
           len(nuevas) == 1 and rec.get('format') == 'v5' and rec.get('gamePassword') == 'clave1' and 'tipoMesa' not in rec and 'enlaceMesa' not in rec, rec)
    if nuevas:
        pg.click('#createdModal button'); pg.wait_for_timeout(300)

    # "Abrir otra mesa a esta hora" copia plataforma y tipo, pero nunca el enlace
    pg.evaluate("openSimilarTable('m2')"); pg.wait_for_timeout(500)
    r.caso('"Abrir otra mesa a esta hora" copia Meia Lua y Jyhad',
           pg.input_value('#tablePlatform') == 'Meia Lua' and pg.is_checked('#tableTipoJyhad') and pg.is_visible('#meiaLuaFields'))
    r.caso('y no copia el enlace de invitación (queda Pública y vacío)', pg.is_checked('#tableAccesoPublica') and pg.input_value('#tableMeiaLink') == '' and not pg.is_visible('#tableMeiaLinkWrap'))
    # Textos de ayuda (3 días de caducidad y recomendación de Privada); el formulario ya quedó abierto
    pg.select_option('#tablePlatform', 'Lackey'); pg.wait_for_timeout(100)
    r.caso('con LackeyCCG no se ve ningún texto de ayuda de Meia Lua',
           not pg.is_visible('#tableAccesoAyuda') and not pg.is_visible('#tableMeiaLinkCaducidad'))
    pg.select_option('#tablePlatform', 'Meia Lua'); pg.wait_for_timeout(100)
    ayuda = pg.inner_text('#tableAccesoAyuda') if pg.is_visible('#tableAccesoAyuda') else ''
    r.caso('con Meia Lua se ve la recomendación de Privada y los 15 minutos',
           'recomendamos Privada' in ayuda and '15 minutos' in ayuda, ayuda)
    r.caso('el aviso de 3 días no se ve mientras la mesa es Pública', not pg.is_visible('#tableMeiaLinkCaducidad'))
    pg.check('#tableAccesoPrivada'); pg.wait_for_timeout(100)
    cad = pg.inner_text('#tableMeiaLinkCaducidad') if pg.is_visible('#tableMeiaLinkCaducidad') else ''
    r.caso('al elegir Privada se ve que el enlace dura 3 días y cómo resolverlo',
           '3 días' in cad and 'Editar enlace de invitación' in cad, cad)
    r.caso('los textos de ayuda caben en pantalla de 390 px sin desplazamiento horizontal',
           pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"))
    r.caso('el botón de la tarjeta se llama justo "Editar enlace de invitación" (como dice el aviso)',
           'Editar enlace de invitación' in open('js/tarjetas.js', encoding='utf-8').read())
    # "Acerca de" menciona Meia Lua
    pg.evaluate("openAboutModal()"); pg.wait_for_timeout(150)
    acerca = pg.inner_text('#aboutModal')
    r.caso('"Acerca de" lista Meia Lua entre las plataformas de las mesas virtuales', 'LackeyCCG, Succubus Club o Meia Lua' in acerca)
    r.caso('"Acerca de" explica Casual/Jyhad, enlace de 3 días y los 15 minutos de las públicas',
           'Casual o Jyhad' in acerca and '3 días' in acerca and '15 minutos' in acerca)
    r.caso('"Acerca de" no cuela la frase opcional de sitio independiente', 'sitio independiente' not in acerca)
    err.revisar()
    ctx.close()
