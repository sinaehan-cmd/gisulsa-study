# 12/01: 폰 보기 개선 — ① 키워드 표 세로로 쌓기(폰) ② 위쪽 필터 고정 해제·한 줄 가로 스크롤, 카드 하나 볼 때 필터 숨김 ③ 🔍는 위 메뉴로, ← 돌아가기는 위 작은 줄로
CSS = """
.read-top { position: static !important; }
.read-filter { flex-wrap: nowrap !important; overflow-x: auto; -webkit-overflow-scrolling: touch; padding-bottom: 2px; }
.read-filter button { white-space: nowrap; flex: 0 0 auto; }
.read-top.focus .subject-row, .read-top.focus .read-filter, .read-top.focus .read-prog { display: none; }
#searchFab { display: none !important; }
/* 12/07: 위 메뉴(🏠 📖 🔄 🔍)는 아래로 내리면 숨고, 위로 조금 올리면 다시 보임 — 폰에서 내용 칸 넓게 */
.mode-bar { transition: transform .2s ease; }
body.top-hide .mode-bar { transform: translateY(-110%); }
.focus-bar { position: static; }
/* 12/08: 폰·태블릿을 가로로 돌리면 가운데 좁은 칸(480px) 대신 화면 너비에 맞춰 보기 */
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
@media (orientation: landscape) and (pointer: coarse) {
  .app, .bottom-bar { max-width: none; }
  .app { padding-left: 8px; padding-right: 8px; }
}
.focus-bar span { flex: 1 1 auto; text-align: center; }
@media (max-width: 640px) {
  .kb-tbl, .kb-tbl tbody, .kb-tbl tr, .kb-tbl th, .kb-tbl td { display: block; width: auto !important; }
  .kb-tbl tr { padding: 8px 0; border-bottom: 1px dashed #e3e1d8; }
  .kb-tbl th { white-space: normal !important; font-size: 11.5px; color: #8a887f; padding: 0 0 2px !important; }
  .kb-tbl td { border-bottom: 0 !important; padding: 1px 0 !important; font-size: 14.5px; }
  .kb-tbl .kb-desc { font-size: 13px; color: #5f5e5a; margin-top: 2px; }
  .cmp-tbl tr.cmp-head { display: none; }
  .cmp-tbl td::before { content: attr(data-h) " · "; font-weight: 700; color: #a05a00; font-size: 12px; }
}
"""
PAIRS = [
    ("</style>", CSS + "</style>"),
    ('<div class="read-top">', '<div class="read-top${readFocus ? \' focus\' : \'\'}">'),
    ('<div class="focus-bar">🔍 찾은 카드 하나만 보는 중 <button onclick="clearFocus()">✕ 목록 보기</button></div>',
     '<div class="focus-bar"><button onclick="history.back()">← 돌아가기</button><span>🔍 찾은 카드</span><button onclick="clearFocus()">✕ 목록</button></div>'),
    ("  else { readFocus = id; openDetail[id] = true; appMode = 'read'; render(); }\n  window.scrollTo(0,0); backBtn(true);",
     "  else { readFocus = id; openDetail[id] = true; appMode = 'read'; render(); }\n  window.scrollTo(0,0); backBtn(fc.type==='problem');"),
    ("  else { readFocus = id; openDetail[id] = true; appMode = 'read'; render(); }\n  window.scrollTo(0,0);\n  backBtn(true);",
     "  else { readFocus = id; openDetail[id] = true; appMode = 'read'; render(); }\n  window.scrollTo(0,0);\n  backBtn(fc.type==='problem');"),
    ('title="새 내용 받기">🔄</button>', 'title="새 내용 받기">🔄</button><button class="mode-btn upd-btn" onclick="openSearch()" title="검색">🔍</button>'),
    ('<table class="kb-tbl cmp-tbl"><tr><th>구분</th>', '<table class="kb-tbl cmp-tbl"><tr class="cmp-head"><th>구분</th>'),
    ("${core.cmp.map((h,i)=>`<td>${esc(r[i+1]||'')}</td>`).join('')}", "${core.cmp.map((h,i)=>`<td data-h=\"${esc(h)}\">${esc(r[i+1]||'')}</td>`).join('')}"),
    # 12/07: 아래로 스크롤하면 위 메뉴 숨김, 위로 올리면 다시 보임
    ("function pullUpdate(manual){",
     "(function(){ let lastY = window.scrollY; window.addEventListener('scroll', function(){ const y = window.scrollY; if(y < 60 || y < lastY - 8) document.body.classList.remove('top-hide'); else if(y > lastY + 8) document.body.classList.add('top-hide'); if(Math.abs(y-lastY) > 8 || y < 60) lastY = y; }, {passive:true}); })();\nfunction pullUpdate(manual){"),
]
