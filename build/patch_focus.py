# 12/01: 🗂 카드 탭 숨김 — 검색·관련 개념은 📖 읽기 안에서 그 카드 하나만 펼쳐 보여줌 (기출 문제 카드만 예전 카드 화면)
PICK_OLD = """  if(appMode==='read'){ const el = document.getElementById('rc_'+id); if(el){ readJump(id); return; } }
  if(typeof flushNote==='function') flushNote();
  navPush({mode: appMode, y: window.scrollY});
  appMode = 'cards'; jumpToRelated(id); window.scrollTo(0,0); backBtn(true);"""
PICK_NEW = """  if(appMode==='read' && !readFocus){ const el = document.getElementById('rc_'+id); if(el){ readJump(id); return; } }
  if(typeof flushNote==='function') flushNote();
  const fc = cards.find(x=>x.id===id); if(!fc) return;
  navPush({mode: appMode, y: window.scrollY, focus: readFocus});
  if(fc.type==='problem'){ appMode = 'cards'; jumpToRelated(id); }
  else { readFocus = id; openDetail[id] = true; appMode = 'read'; render(); }
  window.scrollTo(0,0); backBtn(true);"""
OPEN_OLD = """function openCardFromRead(id){
  navPush({mode: 'read', y: window.scrollY, id: id});
  appMode = 'cards';
  jumpToRelated(id);
  window.scrollTo(0,0);
  backBtn(true);
}"""
OPEN_NEW = """let readFocus = null;
function clearFocus(){ readFocus = null; backBtn(false); render(); window.scrollTo(0,0); }
function openCardFromRead(id){
  const fc = cards.find(x=>x.id===id); if(!fc) return;
  navPush({mode: 'read', y: window.scrollY, id: id, focus: readFocus});
  if(fc.type==='problem'){ appMode = 'cards'; jumpToRelated(id); }
  else { readFocus = id; openDetail[id] = true; appMode = 'read'; render(); }
  window.scrollTo(0,0);
  backBtn(true);
}"""
PAIRS = [
    ("${b('read','📖 읽기')}${b('cards','🗂 카드')}", "${b('read','📖 읽기')}"),
    ("function readPool(){\n", "function readPool(){\n  if(readFocus){ const fc = cards.find(x=>x.id===readFocus); return fc ? [fc] : []; }\n"),
    ('<div class="read-filter">', '${readFocus ? `<div class="focus-bar">🔍 찾은 카드 하나만 보는 중 <button onclick="clearFocus()">✕ 목록 보기</button></div>` : \'\'}<div class="read-filter">'),
    ("  appMode = s.mode; render();", "  appMode = s.mode; readFocus = s.focus||null; render();"),
    (OPEN_OLD, OPEN_NEW),
    (PICK_OLD, PICK_NEW),
    ("function setMode(m){ flushNote(); backBtn(false);", "function setMode(m){ flushNote(); backBtn(false); readFocus = null;"),
    ("function goRead(s, f){ backBtn(false);", "function goRead(s, f){ backBtn(false); readFocus = null;"),
    ("function setReadSubject(s){ readSubject = s;", "function setReadSubject(s){ readFocus = null; readSubject = s;"),
    ("function setReadFilter(f){ readFilter = f;", "function setReadFilter(f){ readFocus = null; readFilter = f;"),
    ("</style>", ".focus-bar { background: #fff6e0; border-radius: 10px; padding: 8px 10px; margin: 6px 0; font-size: 13px; font-weight: 700; color: #7a4b00; display: flex; align-items: center; justify-content: space-between; gap: 8px; }\n.focus-bar button { border: 0; background: #2b2b2b; color: #fff; border-radius: 8px; padding: 6px 10px; font-size: 13px; font-family: inherit; }\n</style>"),
]
