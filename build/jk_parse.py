# 12/15: 🎯 족집게 팡 — 시트 '키워드' 탭(저녁 저장이 build/src/키워드.csv로 저장) → game_cards.json 'jk'
#  열: 토픽 | 덩어리 | 개수 | 키워드(쉼표) | 두음(선택) | 날짜·출처   (한 줄 = 답안 표 한 개)
#  키워드 2개 이상 = 진짜+가짜 섞인 보기에서 다 고르기 / 1개 = 4지선다
import os, re, csv, hashlib

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', '키워드.csv')


def load():
    if not os.path.exists(SRC):
        return []
    out = []
    rows = list(csv.reader(open(SRC, encoding='utf-8-sig', newline='')))
    for r in rows[1:]:
        r = [x.strip() for x in r] + [''] * 6
        topic, chunk, _n, kws, code, src = r[:6]
        items = [k.strip() for k in re.split(r'\s*,\s*', kws) if k.strip()]
        if not (topic and chunk and items) or len(items) > 9:
            continue
        out.append({'id': 'jk:' + hashlib.md5((topic + '|' + chunk).encode()).hexdigest()[:10],
                    'k': 'pick' if len(items) > 1 else 'one', 't': topic, 'q': chunk, 'a': items,
                    'code': code, 'day': (src.split() or [''])[0], 'line': chunk + ' — ' + ' · '.join(items) + (' (' + code + ')' if code else '')})
    return out
