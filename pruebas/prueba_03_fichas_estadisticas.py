"""Fichas de estadísticas por cuenta y guardado separado (mesa primero, estadísticas después)."""
from herramientas import armar_pagina, url_archivo, nuevo_contexto

TITULO = 'Fichas de estadísticas por cuenta y guardado separado'


def _crear(pg):
    pg.click('#openCreateFormBtn'); pg.wait_for_timeout(100)
    pg.fill('#tableName', 'M'); pg.evaluate("document.getElementById('tableDateTime').value='2031-03-10 20:00'"); pg.fill('#tableCreator', 'Ana')
    pg.click('#createTableBtn'); pg.wait_for_timeout(400)


def correr(nav, r):
    ruta = armar_pagina('index.html', {'stats': {}}, 'fichas.html')
    logs = lambda pg: pg.evaluate('window.__store()')['stats'].get('tablesLog', {})

    ctx = nuevo_contexto(nav); pg = ctx.new_page(); err = r.errores_de_pagina(pg)
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(300)
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(200)
    _crear(pg); pg.click('#createdModal button')
    L = logs(pg)
    if not r.caso('al crear se guarda una ficha', len(L) == 1, L):
        return
    nid = list(L)[0]; f = L[nid]
    r.caso('al crear: la ficha guarda la cuenta del organizador', f.get('owner') == 'uidA' and f.get('uids') == {'uidA': True}, f)
    pg.click(f'#card-custom-{nid} >> text=Anotar a otra persona'); pg.wait_for_timeout(100)
    pg.fill('#joinNick', 'Amigo'); pg.click('#joinSubmitBtn'); pg.wait_for_timeout(300)
    f = logs(pg)[nid]
    r.caso('persona anotada por el organizador: cuenta por nick, no por cuenta', f['uids'] == {'uidA': True} and 'amigo' in f['players'], f)
    for u, n in [('uidB', 'Beto'), ('uidC', 'Caro'), ('uidD', 'Dani')]:
        pg.evaluate(f"window.__setUser({{uid:'{u}', displayName:'{n}'}})"); pg.wait_for_timeout(200)
        pg.click(f'#card-custom-{nid} >> text=¡Unirme a esta Mesa!'); pg.wait_for_timeout(100)
        pg.fill('#joinNick', n); pg.click('#joinSubmitBtn'); pg.wait_for_timeout(300)
    f = logs(pg)[nid]
    r.caso('cada jugador que se une queda con su cuenta', set(f['uids']) == {'uidA', 'uidB', 'uidC', 'uidD'}, f['uids'])
    r.caso('mesa con 5 jugadores: queda marcada como llena y como "llegó a 5"', f.get('filled') is True and f.get('filled5') is True, f)
    pg.evaluate("window.__setUser({uid:'uidE', displayName:'Eli'})"); pg.wait_for_timeout(200)
    pg.click(f'#card-custom-{nid} >> text=Apuntarme como suplente'); pg.wait_for_timeout(100)
    pg.fill('#joinNick', 'Eli'); pg.click('#joinSubmitBtn'); pg.wait_for_timeout(300)
    f = logs(pg)[nid]
    r.caso('el suplente no cuenta como jugador (solo en suplentes)', 'uidE' not in f['uids'] and 'eli' in f.get('subs', {}))
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(300)
    pg.locator(f'#card-custom-{nid} span:has-text("Beto") >> button[title="Remover jugador"]').click(); pg.wait_for_timeout(100)
    pg.click('#uiDialogConfirm'); pg.wait_for_timeout(300); pg.click('#uiDialogCancel')
    f = logs(pg)[nid]
    r.caso('el suplente que sube queda con su cuenta; el que salió se conserva', 'uidE' in f['uids'] and 'uidB' in f['uids'], f['uids'])
    err.revisar()
    ctx.close()

    # Firebase rechaza las estadísticas: la mesa se crea igual
    ctx = nuevo_contexto(nav); pg = ctx.new_page(); err = r.errores_de_pagina(pg, 'sin errores de JavaScript (estadísticas rechazadas)')
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(300)
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(200)
    r.caso('el nombre de la mesa está limitado a 60 caracteres', pg.get_attribute('#tableName', 'maxlength') == '60')
    pg.evaluate("() => { window.__failNext = (u) => Object.keys(u).some(k => k.startsWith('stats/')); }")
    _crear(pg)
    st = pg.evaluate('window.__store()')
    r.caso('si las estadísticas fallan, la mesa se crea igual y aparece el aviso de éxito', len(st.get('vtes_records', {})) == 1 and pg.is_visible('#createdModal'))
    r.caso('las estadísticas rechazadas no se guardan', 'tablesLog' not in st['stats'])
    w = pg.evaluate('window.__writes')
    r.caso('mesa y estadísticas se guardan en pasos separados', all(not any(k.startswith('stats/') for k in x) or all(k.startswith('stats/') for k in x) for x in w))
    err.revisar()
    ctx.close()

    # Regla real de Firebase: "owner" solo se escribe si la ficha aún no lo
    # tiene, y una ficha nueva necesita modality/startAt. Antes del arreglo
    # (9 dic 2026), unirse reescribía "owner" y se perdía el registro entero.
    ctx = nuevo_contexto(nav); pg = ctx.new_page(); err = r.errores_de_pagina(pg, 'sin errores de JavaScript (regla de owner)')
    pg.goto(url_archivo(ruta)); pg.wait_for_timeout(300)
    pg.evaluate("""() => { window.__rules = (u, getAt) => Object.keys(u).some(k => {
        const m = k.match(/^stats\\/tablesLog\\/([^/]+)\\/owner$/);
        if (!m) return false;
        if (getAt(k) != null) return true;
        return getAt('stats/tablesLog/' + m[1]) == null && !(('stats/tablesLog/' + m[1] + '/modality') in u);
    }); }""")
    pg.evaluate("window.__setUser({uid:'uidA', displayName:'Ana'})"); pg.wait_for_timeout(200)
    _crear(pg); pg.click('#createdModal button'); pg.wait_for_timeout(200)
    L = logs(pg); nid = list(L)[0]
    r.caso('con la regla real: al crear, la ficha guarda al organizador', L[nid].get('owner') == 'uidA', L[nid])
    for u, n in [('uidB', 'Beto'), ('uidC', 'Caro'), ('uidD', 'Dani')]:
        pg.evaluate(f"window.__setUser({{uid:'{u}', displayName:'{n}'}})"); pg.wait_for_timeout(200)
        pg.click(f'#card-custom-{nid} >> text=¡Unirme a esta Mesa!'); pg.wait_for_timeout(100)
        pg.fill('#joinNick', n); pg.click('#joinSubmitBtn'); pg.wait_for_timeout(400)
    f = logs(pg)[nid]
    r.caso('con la regla real: quien se une a una mesa ya creada queda registrado', set(f.get('players', {})) == {'ana', 'beto', 'caro', 'dani'}, f.get('players'))
    r.caso('con la regla real: la mesa de 4 queda marcada como llena', f.get('filled') is True, f)
    r.caso('mesa con 4 jugadores: NO queda marcada como "llegó a 5"', 'filled5' not in f, f)
    r.caso('con la regla real: el organizador de la ficha no cambia', f.get('owner') == 'uidA', f.get('owner'))
    err.revisar()
    ctx.close()
