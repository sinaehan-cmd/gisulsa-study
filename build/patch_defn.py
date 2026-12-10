# 12/10: ✏️ 정의 빈칸 — 토픽마다 정의 한 줄 + 키워드 3개 가리기 (데이터 build/defn_data.py)
#  → app/defn_cards.json · app/정의빈칸.html (페이지가 열 때 깃의 defn_cards.json으로 새 카드를 받음)
#  → 암기노트 위 메뉴에 ✏️ 버튼
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))

PAIRS = [
    ("""title="두음 게임">🎮</button></div>""",
     """title="두음 게임">🎮</button><button class="mode-btn upd-btn" onclick="window.open('정의빈칸.html','_blank')" title="정의 빈칸">✏️</button></div>"""),
]


def check(items, groups, card_ids):
    keys = set()
    for x in items:
        k = x['k']
        if k in keys: raise SystemExit('defn dup key ' + k)
        keys.add(k)
        if x['g'] not in groups: raise SystemExit('defn group missing %s %s' % (k, x['g']))
        if x.get('c') and x['c'] not in card_ids: raise SystemExit('defn card id missing %s -> %s' % (k, x['c']))
        rest = x['d']
        for b in x['b']:
            if not b or b not in rest: raise SystemExit('defn blank not in order %s: %s' % (k, b))
            rest = rest[rest.index(b) + len(b):]


def write(cards, ver, app_dir):
    import importlib, sys
    sys.path.insert(0, HERE)
    import defn_data
    importlib.reload(defn_data)
    items = [dict(x) for x in defn_data.DEFN]
    check(items, defn_data.GROUPS, {c['id'] for c in cards})
    imp = {c['id']: c.get('imp') for c in cards}
    for x in items:
        if not x.get('imp') and x.get('c') and imp.get(x['c']): x['imp'] = imp[x['c']]
    data = {'ver': ver, 'groups': defn_data.GROUPS, 'items': items}
    js = json.dumps(data, ensure_ascii=False)
    open(os.path.join(app_dir, 'defn_cards.json'), 'w', encoding='utf-8').write(js)
    tpl = open(os.path.join(HERE, 'defn', 'template.html'), encoding='utf-8').read()
    assert tpl.count('__DATA__') == 1
    open(os.path.join(app_dir, '정의빈칸.html'), 'w', encoding='utf-8').write(tpl.replace('__DATA__', js.replace('</', '<\\/')))
    return data
