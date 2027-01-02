# 12/09: 🎮 두음 게임(암기팡) — 암기노트와 코드는 따로, 문제 데이터는 같이
#  - 두음 팡 = GPT가 만든 시트 두음 그대로 (build/game/template.html 안 seed)
#  - 정의 팡 · 키워드 팡 = 암기노트 카드(정의 · 키워드 표)에서 build 때마다 새로 뽑음 → app/game_cards.json
#  - 게임 문제마다 '📖 암기노트에서 이 카드 보기' → 암기노트_최신.html#card=카드id
#  - 암기노트 위 메뉴에 🎮 버튼
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_DIV = re.compile(r'목차|답안|틀$|두음|암기|노래|기출|헷갈|주의|❌|예$|예시|사례|숫자')
MAX_ANS = 90
GAME_SKIP = {'kb_aieth2020'}   # 1/1 시내 요청: 2020 윤리기준은 게임에서만 뺌(암기노트 카드는 그대로)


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
        if c.get('type') not in ('concept', 'compare') or c.get('id') in GAME_SKIP:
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
    dueum, skipped = dueum_topics()
    try:
        from jk_parse import load as _jk_load   # 12/15 🎯 족집게 팡
        jk = _jk_load(items)
    except Exception as e:
        print('jk parse failed', e); jk = []
    from flow_parse import load as _flow_load   # 12/25 🧭 순서표
    data = {'ver': ver, 'cards': items, 'dueum': dueum, 'dueumSkipped': skipped, 'jk': jk, 'flow': _flow_load()}
    import game_focus                            # 1/2 ☀️ 오늘 것 · ⭐ 중요한 것 (배운 날 dt · 기출 회차 수 n)
    try:
        from kb_data import RECENT
    except ImportError:
        RECENT = []
    return game_focus.add(data, ver, set(RECENT), {j['id']: j.pop('learn', '') for j in jk}, _dueum_memo())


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


# 12/09: 두음 팡도 매일 늘게 — 시트 '두음' 탭 사본(build/src/두음.csv, 저녁 저장이 갱신)에서
# GPT 게임에 아직 없는 두음을 골라 game_cards.json 'dueum'에 넣는다. 게임이 열 때 합침(시트 권한 없어도 됨)
import csv
SUBJ_MAP = {'경영': 'IT경영', 'SW': 'SW공학', 'PM': '프로젝트관리', 'DB': '데이터베이스', '공통': 'IT경영'}
CODE_OK = re.compile(r'^[가-힣A-Za-z0-9]{1,12}$')


def _dueum_memo():
    path = os.path.join(HERE, 'src', '두음.csv')
    if not os.path.exists(path):
        return {}
    out = {}
    for r in csv.reader(open(path, encoding='utf-8-sig', newline='')):
        r = (r + [''] * 5)[:5]
        if r[2].strip() and r[0].strip() not in ('과목', '규칙'):
            out[re.sub(r'[\s·/]', '', r[2])] = (r[1].strip(), r[4])
    return out


def _seed_codes():
    tpl = open(os.path.join(HERE, 'game', 'template.html'), encoding='utf-8').read()
    m = re.search(r'<script id="seed" type="application/json">(.*?)</script>', tpl, re.S)
    seed = json.loads(m.group(1))
    return {x['code'] for t in seed['topics'] for x in t['mnemonics']}


def dueum_topics():
    path = os.path.join(HERE, 'src', '두음.csv')
    if not os.path.exists(path):
        return [], []
    have = _seed_codes()
    out, skipped = [], []
    for r in csv.reader(open(path, encoding='utf-8-sig')):
        r = (r + [''] * 5)[:5]
        subj, topic, code, terms, memo = [x.strip() for x in r]
        if not code or not terms or subj in ('과목', '규칙') or '확인 필요' in memo:
            continue
        c = re.sub(r'[\s·/]' if re.search('[가-힣]', code) else r'[\s·]', '', code)  # 12/22: '목도권공코 / 메통연신이'처럼 / 로 나눈 한글 두음도 넣음
        ts = [x.strip() for x in re.split(r'\s+(?:·|→)\s+', terms) if x.strip()]
        if c in have:
            continue
        if len(c) != len(ts):  # 12/09 밤: '클래스·개체 / 객체 속성·…'처럼 붙은 · 와 / 로 쓴 풀이도 나눠 봄
            ts2 = [x.strip() for x in re.split(r'\s*(?:·|→|/)\s*', terms) if x.strip()]
            hit = sum(ch in t or t[:1].isascii() for ch, t in zip(c, ts2))  # 영문 풀이(Reduce-Scatter 등)는 음차라 맞은 걸로 봄
            if len(c) == len(ts2) and not any('=' in t for t in ts2) and hit * 3 >= len(c) * 2:
                ts = ts2
        if not CODE_OK.match(c) or len(c) != len(ts):
            skipped.append(topic); continue
        have.add(c)
        out.append({'id': 'sheet-' + c, 'subject': SUBJ_MAP.get(subj, subj), 'title': topic, 'definition': '', 'blanks': [],
                    'mnemonics': [{'label': topic, 'code': c, 'terms': ts}], 'keywords': []})
    return out, skipped
