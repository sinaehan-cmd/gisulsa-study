# 12/09: 🎮 두음 게임(암기팡) — 암기노트와 코드는 따로, 문제 데이터는 같이
#  - 두음 팡 = GPT가 만든 시트 두음 그대로 (build/game/template.html 안 seed)
#  - 정의 팡 · 키워드 팡 = 암기노트 카드(정의 · 키워드 표)에서 build 때마다 새로 뽑음 → app/game_cards.json
#  - 게임 문제마다 '📖 암기노트에서 이 카드 보기' → 암기노트_최신.html#card=카드id
#  - 암기노트 위 메뉴에 🎮 버튼
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIV = re.compile(r'목차|답안|틀$|두음|암기|노래|기출|헷갈|주의|❌|예$|예시|사례|숫자')
MAX_ANS = 90


def _rows(c):
    core = c.get('core') or {}
    kb = core.get('kb') or [[r.get('div', ''), r.get('comp', ''), r.get('desc', '')]
                            for r in (c.get('rows') or []) if r.get('comp') or r.get('div')]
    cmp = core.get('cmp') or []
    out, order = {}, []
    for r in kb:
        r = list(r) + ['', '']
        div = (r[0] or '').strip()
        if not div or SKIP_DIV.search(div):
            continue
        if cmp:
            vals = [str(x or '').strip() for x in r[1:1 + len(cmp)]]
            if not all(vals):
                continue
            ans = ' / '.join(vals)
        else:
            ans = (r[1] or '').strip()
        if not ans:
            continue
        if div not in out:
            out[div] = []; order.append(div)
        out[div].append(ans)
    res = []
    for div in order:
        ans = ' · '.join(out[div])
        if len(ans) <= MAX_ANS:
            res.append([div, ans])
    return res, cmp


def export(cards, ver):
    items = []
    for c in cards:
        if c.get('type') not in ('concept', 'compare'):
            continue
        k, cmp = _rows(c)
        d = (c.get('def') or '').strip()
        if cmp or c.get('type') == 'compare' or len(d) < 12:
            d = ''          # 비교 카드의 '~ 비교' 정의는 문제로 안 냄
        if not d and not k:
            continue
        it = {'i': c['id'], 's': c.get('subject', ''), 't': c.get('title', ''), 'd': d, 'k': k}
        if cmp: it['h'] = ' / '.join(cmp)
        if c.get('imp'): it['imp'] = c['imp']
        items.append(it)
    return {'ver': ver, 'cards': items}


def write(cards, ver, app_dir):
    data = export(cards, ver)
    js = json.dumps(data, ensure_ascii=False)
    open(os.path.join(app_dir, 'game_cards.json'), 'w', encoding='utf-8').write(js)
    tpl = open(os.path.join(HERE, 'game', 'template.html'), encoding='utf-8').read()
    assert tpl.count('__CARDS__') == 1
    html = tpl.replace('__CARDS__', js.replace('</', '<\\/'))
    open(os.path.join(app_dir, '두음게임.html'), 'w', encoding='utf-8').write(html)
    return data


# 암기노트 쪽: 🎮 버튼 + 주소 #card=id / #q=검색어 로 열기
PAIRS = [
    # 12/09: 🎮까지 버튼 5개라 '오늘'·'읽기' 글씨가 두 줄로 깨짐 → 아이콘만
    ("${b('home','🏠 오늘')}${b('read','📖 읽기')}", "${b('home','🏠')}${b('read','📖')}"),
    ("""title="새 내용 받기">🔄</button><button class="mode-btn upd-btn" onclick="openSearch()" title="검색">🔍</button></div>""",
     """title="새 내용 받기">🔄</button><button class="mode-btn upd-btn" onclick="openSearch()" title="검색">🔍</button><button class="mode-btn upd-btn" onclick="window.open('두음게임.html','_blank')" title="두음 게임">🎮</button></div>"""),
    ("loadCards();\nsetTimeout(()=>pullUpdate(false), 800);",
     """loadCards();
function openFromHash(){
  const p = new URLSearchParams((location.hash||'').slice(1));
  const id = p.get('card'), q = p.get('q');
  if(id && cards.find(x=>x.id===id)){ pickSearch(id); return; }
  if(q){ openSearch(); const i = document.getElementById('searchIn'); if(i){ i.value = q; i.dispatchEvent(new Event('input')); } }
}
window.addEventListener('hashchange', openFromHash);
setTimeout(openFromHash, 50);
setTimeout(()=>pullUpdate(false), 800);"""),
]
