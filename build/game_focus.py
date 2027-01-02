# 2027-01-02 시내 '키워드 팡이 3,000개라 엄두가 안 난다, 중요한 것·오늘 것만 보고 싶다'
#  game_cards.json 에 칸 두 개를 더한다 (없어도 게임은 전처럼 돈다)
#   dt = 배운 날 'YYYY-MM-DD'  : 카드 = 그날 RECENT 또는 같은 토픽의 키워드 탭 '배움' 날짜 / 족집게 = '배움' 칸 / 두음 = 비고의 가장 늦은 날짜
#   n  = 기출에 나온 회차 수(120회부터, 정보관리·컴시응) : 토픽 이름이 문제에 들어 있는 회차. 두음·족집게는 출처에 적은 회차도 봄
import os, re, csv, datetime

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src')
MD = re.compile(r'(?<![\d/.])(\d{1,2})/(\d{1,2})(?![\d/])')
RND = re.compile(r'(?<!\d)(1[2-9]\d)회')
GENERIC = {'모니터', '활용', '개념', '비교', '유형', '인덱스', '데이터베이스', '서비스', '클라우드'}


def ver_day(ver):
    m = re.search(r'(\d{4})(\d\d)(\d\d)', ver)
    return datetime.date(*map(int, m.groups())) if m else datetime.date.today()


def last_day(text, base):
    """'1/1 GPT' → 2027-01-01. 해가 안 적혀 있어 저장 날짜(base)에서 일주일 뒤까지만 올해로 보고, 그보다 뒤면 지난해."""
    best = None
    for mo, d in MD.findall(text or ''):
        for y in (base.year + 1, base.year, base.year - 1):
            try:
                x = datetime.date(y, int(mo), int(d))
            except ValueError:
                continue
            if x <= base + datetime.timedelta(7):
                best = max(best, x) if best else x
                break
    return best.isoformat() if best else ''


def _n(t):
    return re.sub(r'[\s·.,/\-–—()\[\]]', '', (t or '')).lower()


def _exam():
    p = os.path.join(SRC, '기출문제_120회부터.csv')
    if not os.path.exists(p):
        return []
    return [(int(r['회차']), r['문제'].lower(), _n(r['문제'])) for r in csv.DictReader(open(p, encoding='utf-8-sig', newline=''))]


def _names(title):
    out = []
    for x in [re.sub(r'[(（].*?[)）]', '', title)] + re.findall(r'[(（](.*?)[)）]', title):
        x = re.sub(r'(란|의 이해)$', '', x.strip())
        if len(_n(x)) >= 3 and x not in GENERIC and not re.search(r'^\d+$', _n(x)):
            out.append(x)
    return out


def _hit(name, low, flat):
    if re.fullmatch(r'[A-Za-z0-9 .+/&-]+', name):          # 영어 약자는 낱말로 (RAG ≠ storage)
        return re.search(r'(?<![a-z0-9])' + re.escape(name.lower()) + r'(?![a-z0-9])', low) is not None
    return _n(name) in flat


def rounds(title, exam):
    parts = [p for p in re.split(r'\s+vs\.?\s+', title) if p.strip()]
    got = set()
    for rd, low, flat in exam:
        if all(any(_hit(nm, low, flat) for nm in _names(p)) for p in parts):
            got.add(rd)
    return got


def add(data, ver, recent, jk_days, dueum_memo):
    """data = patch_game.export 결과. jk_days = {족집게 id: 배움 칸}, dueum_memo = {두음: 비고}"""
    from jk_parse import _core
    base, exam = ver_day(ver), _exam()
    topic_day = {}
    for j in data['jk']:
        dt = last_day(jk_days.get(j['id'], ''), base)
        if dt:
            j['dt'] = dt
            k = _core(j['t']).lower()
            topic_day[k] = max(dt, topic_day.get(k, ''))
        j['n'] = len(rounds(j['t'], exam) | {int(x) for x in RND.findall(j.pop('src', ''))})
    for c in data['cards']:
        dt = topic_day.get(_core(c['t']).lower(), '')
        if c['i'] in recent:
            dt = max(dt, base.isoformat())
        if dt:
            c['dt'] = dt
        n = len(rounds(c['t'], exam))
        if n:
            c['n'] = n
    data['mn'] = {}
    for code, (title, memo) in dueum_memo.items():
        data['mn'][code] = [last_day(memo, base), len(rounds(title, exam) | {int(x) for x in RND.findall(memo)})]
    return data
