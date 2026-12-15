# 12/15: 🎯 족집게 팡 — 시트 '키워드' 탭(저녁 저장이 build/src/키워드.csv로 저장) → game_cards.json 'jk'
#  열: 토픽 | 덩어리 | 개수 | 키워드(쉼표) | 두음(선택) | 날짜·출처 | 과목(선택)   (한 줄 = 답안 표 한 개)
#  과목(s): G칸 → 같은 이름 카드의 과목 → 낱말 규칙 → 출처(모의 .. DS) 순으로 정함 (12/15 과목 필터)
#  키워드 2개 이상 = 진짜+가짜 섞인 보기에서 다 고르기 / 1개 = 4지선다
import os, re, csv, hashlib

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', '키워드.csv')


SUBJ_RULES = [(r'AI 컨텍스트 플랫폼|AI 안경', '디지털서비스'), (r'^AI|인공지능|생성형 AI|LLM|앙상블|ROC', 'AI'), (r'DBMS|SQL|데이터베이스|옵티마이저', '데이터베이스'),
              (r'접근제어|인증|암호|보안', '보안'), (r'감리|PMO|SW ', 'SW공학')]
SRC_SUBJ = {'DS': '디지털서비스', 'AI': 'AI', 'SW': 'SW공학', 'DB': '데이터베이스', '보안': '보안', 'CAOS': 'CA/OS', '경영': 'IT경영', 'NW': '네트워크'}


def _core(t):
    return re.sub(r'\s+', '', re.sub(r'\(.*?\)', '', t or ''))


def _subject(topic, src, cards):
    best, bl = '', 0
    ct = _core(topic)
    for c in cards or []:
        k = _core(c.get('t'))
        if len(k) >= 3 and (k == ct or (k in ct and len(k) >= 4)) and len(k) > bl:
            best, bl = c.get('s', ''), len(k)
    if best:
        return best
    for pat, sub in SUBJ_RULES:
        if re.search(pat, topic):
            return sub
    m = re.search(r'모의\s+\S+\s+(\S+)', src)
    if m and m.group(1) in SRC_SUBJ:
        return SRC_SUBJ[m.group(1)]
    return '기타'


def load(cards=None):
    if not os.path.exists(SRC):
        return []
    out = []
    rows = list(csv.reader(open(SRC, encoding='utf-8-sig', newline='')))
    for r in rows[1:]:
        r = [x.strip() for x in r] + [''] * 7
        topic, chunk, _n, kws, code, src, subj = r[:7]
        items = [k.strip() for k in re.split(r'\s*,\s*', kws) if k.strip()]
        if not (topic and chunk and items) or len(items) > 9:
            continue
        out.append({'id': 'jk:' + hashlib.md5((topic + '|' + chunk).encode()).hexdigest()[:10],
                    'k': 'pick' if len(items) > 1 else 'one', 't': topic, 's': subj or _subject(topic, src, cards), 'q': chunk, 'a': items,
                    'code': code, 'day': (src.split() or [''])[0], 'line': chunk + ' — ' + ' · '.join(items) + (' (' + code + ')' if code else '')})
    return out
