# 12/25: 🧭 순서표 — 시트 '순서표' 탭(build/src/순서표.csv) → game_cards.json 'flow' → 두음팡 🧭 화면
#  열(머리줄 이름으로 찾음): 토픽 | 과목 | 개념 한 줄 | 번호 | 구분(순서) | 걸 단어 | 설명 | 생기는 문제 | 막는 방패 | 날짜·출처
#  한 줄 = 순서 한 칸. 토픽·과목·개념·출처는 첫 줄에만 적고, 토픽 칸이 빈 줄은 바로 위 토픽에 이어진다.
import os, csv, hashlib

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', '순서표.csv')
COLS = {'t': '토픽', 's': '과목', 'd': '개념', 'q': '구분', 'w': '걸 단어', 'e': '설명', 'p': '생기는 문제', 'g': '막는 방패', 'src': '날짜'}


def load(path=SRC):
    if not os.path.exists(path):
        return []
    rows = list(csv.reader(open(path, encoding='utf-8-sig', newline='')))
    if not rows:
        return []
    head = [h.strip() for h in rows[0]]
    at = {k: next((i for i, h in enumerate(head) if h.startswith(v)), None) for k, v in COLS.items()}
    missing = [COLS[k] for k in ('t', 'q', 'w') if at[k] is None]
    if missing:
        raise ValueError('순서표 머리줄에 없는 칸: ' + ', '.join(missing))
    out, by = [], {}
    cur = None
    for r in rows[1:]:
        v = {k: (r[i].strip() if i is not None and i < len(r) else '') for k, i in at.items()}
        if v['t']:
            cur = by.get(v['t'])
            if cur is None:
                cur = {'id': 'flow:' + hashlib.md5(v['t'].encode()).hexdigest()[:10], 't': v['t'], 's': v['s'] or '기타',
                       'd': v['d'], 'src': v['src'], 'r': []}
                by[v['t']] = cur
                out.append(cur)
        if cur is None or not (v['q'] and v['w']):
            continue
        step = {'q': v['q'], 'w': v['w']}
        for k in ('e', 'p', 'g'):
            if v[k]:
                step[k] = v[k]
        cur['r'].append(step)
    return [t for t in out if t['r']]
