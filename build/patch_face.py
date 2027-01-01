# 12/25: 👁 초간단 보기 = 📖 정의 한 줄 · 🎵 두음 · 🔑 핵심 키워드(또는 🧭 순서) — 학생 요청 "간단하게 보는 데다 정의, 두음, 키워드"
#  키워드는 build/face_data.py(FACE·FLOW). 없는 카드는 kw 앞쪽에서 자동 5개. 🙈 가리기를 켜면 제목만 남고 한 줄씩 눌러서 맞춰 보기.
import re, json
from face_data import FACE, FLOW, OLD
import flow_parse


def _n(x):
    return re.sub(r'[^0-9a-z가-힣α-ωθε+=<>×−]', '', (x or '').lower())


def _text(c):
    return _n(json.dumps({k: c.get(k) for k in ('title', 'en', 'def', 'features', 'rows', 'core', 'compareRows', 'itemAName', 'itemBName', 'note')}, ensure_ascii=False))


def _split(kw):
    """괄호 밖의 ' · ' 와 ' / ' 에서만 나눈다"""
    out, cur, dep = [], '', 0
    for part in re.split(r'( · | / )', kw or ''):
        if part in (' · ', ' / ') and dep <= 0:
            out.append(cur); cur = ''; continue
        cur += part
        dep += part.count('(') - part.count(')')
    return [x.strip() for x in out + [cur] if x.strip()]


def _auto(c):
    core = c.get('core') or {}
    kw = core.get('kw') or ' · '.join(list(c.get('features') or []) + [r.get('comp') or '' for r in c.get('rows') or []])
    segs = [x for x in _split(kw) if len(x) <= 40] or _split(kw)
    shown = _n((c.get('def') or core.get('one') or '') + (core.get('mnem') or ''))
    fresh = [x for x in segs if _n(x) not in shown]      # 정의·두음에 이미 보이는 말은 뒤로
    return (fresh + [x for x in segs if x not in fresh])[:5]


def make(cards):
    """카드 id → {'k': [키워드]} 또는 {'s': [[순서, 걸 단어], ...]}"""
    flows = {t['t']: t for t in flow_parse.load()}
    out, warn = {}, []
    for c in cards:
        if c.get('type') not in ('concept', 'compare'):
            continue
        cid = c['id']
        if cid in FLOW:
            if FLOW[cid] in flows:
                out[cid] = {'s': [[r['q'], r['w']] for r in flows[FLOW[cid]]['r']]}
                continue
            warn.append('순서표에 없는 토픽 %s (%s)' % (FLOW[cid], cid))
        ks = FACE.get(cid)
        if ks:
            t = _text(c); ok = []
            for k in ks:
                bad = [p for s in k.split('↔') for p in re.split(r'·|→|, ', s) if _n(p) and _n(p) not in t]
                if bad: warn.append('%s: 카드에 없는 말 %s' % (cid, bad))
                else: ok.append(k)
            ks = ok
        ks = ks or _auto(c)
        if ks: out[cid] = {'k': ks}
        if cid in OLD: out[cid]['old'] = OLD[cid]
    for w in warn: print('face 확인:', w)
    return out


JS = """let faceOpen = {};
function faceShow(id, part){ faceOpen[id+'|'+part] = true; const c = cards.find(x=>x.id===id); const el = document.getElementById('rc_'+id); if(el && c) el.outerHTML = rcardHtml(c); }
function faceHtml(c, core, hidden){
  const f = FACE_MAP[c.id] || {k: (core.kw||'').split(' · ').filter(Boolean).slice(0,5)};
  if(f.old) return `<div class="face-old">⚠️ ${esc(f.old[0])}</div><button class="face-go" onclick="readJump('${f.old[1]}')">👉 ${esc(f.old[2])}</button>`;
  const line = (part, label, cls, html) => !html ? '' : (hidden && !faceOpen[c.id+'|'+part])
    ? `<button class="face-hide" onclick="faceShow('${c.id}','${part}')">${label} <span>말해 보고 누르기</span></button>`
    : `<div class="${cls}">${html}</div>`;
  const def = c.def || core.one || '';
  const kw = f.s
    ? f.s.map((x,i)=>`<span class="face-step"><b>${i?'':'🧭 '}${i+1}. ${esc(x[0])}</b> ${esc(x[1])}</span>`).join('')
    : (f.k||[]).length ? '🔑 ' + f.k.map(x=>`<span class="face-k">${esc(x)}</span>`).join('<i> · </i>') : '';
  return line('d', '📖 정의', 'face-def', def ? '📖 ' + esc(def) : '')
    + line('m', '🎵 두음', 'r-mnem', core.mnem ? '🎵 ' + esc(core.mnem) : '')
    + line('k', f.s ? '🧭 순서 · 키워드' : '🔑 키워드', f.s ? 'face-kw face-flow' : 'face-kw', kw);
}
"""
CSS = """
.face-old { margin-top: 7px; background: #fdf1dc; color: #6b4300; border-radius: 9px; padding: 8px 10px; font-size: 14px; font-weight: 700; word-break: keep-all; }
.face-go { display: block; width: 100%; margin-top: 7px; border: 0; background: #173f73; color: #fff; border-radius: 9px; padding: 11px; font-size: 14px; font-weight: 700; font-family: inherit; }
.face-def { font-size: 14.5px; color: #2c2c2a; line-height: 1.55; margin-top: 7px; word-break: keep-all; overflow-wrap: anywhere; }
.face-kw { margin-top: 7px; background: #eef4fb; color: #173f73; border-radius: 9px; padding: 7px 10px; font-size: 13.5px; font-weight: 700; line-height: 1.6; word-break: keep-all; overflow-wrap: anywhere; }
.face-kw i { font-style: normal; font-weight: 400; color: #8aa3c2; }
.face-step { display: block; font-weight: 400; } .face-step b { font-weight: 700; margin-right: 4px; }
.face-hide { display: block; width: 100%; text-align: left; margin-top: 7px; border: 1px dashed #b4b2a9; background: #faf9f5; color: #444441; border-radius: 9px; padding: 10px; font-size: 14px; font-weight: 700; font-family: inherit; }
.face-hide span { font-weight: 400; color: #8a887f; font-size: 12.5px; margin-left: 4px; }
"""


def pairs(face):
    data = json.dumps(face, ensure_ascii=False).replace('</', '<\\/')
    return [
        ('</style>', CSS + '</style>'),
        ('function rcardHtml(c){\n', 'const FACE_MAP = ' + data + ';\n' + JS + 'function rcardHtml(c){\n'),
        ('    ${hidden ? `<button class="reveal-btn"', '    ${(readView===\'mini\' || (FACE_MAP[c.id]||{}).old) ? faceHtml(c, core, hidden) : hidden ? `<button class="reveal-btn"'),
        # 옛 기준 카드: 폰에 저장돼 있던 두음도 지움
        ("  if(p.mnem && !core.mnem) core.mnem = p.mnem;\n", "  if(p.mnem && !core.mnem) core.mnem = p.mnem;\n  if(" + json.dumps(list(OLD)) + ".includes(c.id)) core.mnem = '';\n"),
        ('revealed = {}; try{', 'revealed = {}; faceOpen = {}; try{'),
        ("    Object.assign(TB_MAP, u.tb||{});", "    Object.assign(TB_MAP, u.tb||{});\n    Object.assign(FACE_MAP, u.face||{});"),
    ]
