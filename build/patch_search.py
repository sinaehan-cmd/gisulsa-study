# 11/29: ① 간단·길게 보기 앞면에 정의 한 줄 (회색 작은 글씨)
#        ② 🔍 어디서나 검색 — 띄어쓰기·기호 무시, 오타 1~2자 허용(한글은 자모 단위), 초성 검색

DEF_OLD = "    ${readView!=='mini' ? (core.kw ? `<div class=\"r-kw\">🔑 ${esc(core.kw)}</div>`"
DEF_NEW = "    ${readView!=='mini' && core.kw && c.def ? `<div class=\"r-def\">${esc(c.def)}</div>` : ''}\n" + DEF_OLD

CSS = """
.r-def { font-size: 13px; color: #6b6a64; line-height: 1.5; margin-top: 6px; }
#searchFab { position: fixed; right: 14px; bottom: 74px; z-index: 60; width: 48px; height: 48px; border-radius: 24px; border: 0; background: #2b2b2b; color: #fff; font-size: 20px; box-shadow: 0 4px 12px rgba(0,0,0,.25); cursor: pointer; }
#searchOv { position: fixed; inset: 0; z-index: 70; background: rgba(30,30,28,.45); display: none; }
#searchOv.show { display: block; }
#searchBox { background: #fff; max-width: 640px; margin: 0 auto; min-height: 100%; max-height: 100%; overflow-y: auto; padding: 14px 16px 40px; box-sizing: border-box; }
#searchIn { width: 100%; box-sizing: border-box; border: 2px solid #2b2b2b; border-radius: 10px; padding: 11px 12px; font-size: 16px; font-family: inherit; }
.s-top { display: flex; gap: 8px; align-items: center; }
.s-top button { border: 0; background: #eeece2; border-radius: 10px; padding: 11px 13px; font-size: 14px; font-family: inherit; white-space: nowrap; }
.s-hint { font-size: 12px; color: #888780; margin: 8px 2px; }
.s-item { padding: 10px 4px; border-bottom: 1px solid #eeece2; cursor: pointer; }
.s-item:hover { background: #faf9f5; }
.s-t { font-weight: 700; font-size: 15px; color: #2c2c2a; }
.s-sub { font-size: 11px; color: #888780; margin-left: 6px; font-weight: 400; }
.s-k { font-size: 12.5px; color: #6b6a64; margin-top: 3px; line-height: 1.45; overflow: hidden; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }
.s-why { font-size: 11px; color: #a05a00; margin-left: 6px; }
"""

JS = r"""
// ---------- 🔍 어디서나 검색 ----------
const _CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ';
const _JUNG = ['ㅏ','ㅐ','ㅑ','ㅒ','ㅓ','ㅔ','ㅕ','ㅖ','ㅗ','ㅘ','ㅙ','ㅚ','ㅛ','ㅜ','ㅝ','ㅞ','ㅟ','ㅠ','ㅡ','ㅢ','ㅣ'];
const _JONG = ['','ㄱ','ㄲ','ㄳ','ㄴ','ㄵ','ㄶ','ㄷ','ㄹ','ㄺ','ㄻ','ㄼ','ㄽ','ㄾ','ㄿ','ㅀ','ㅁ','ㅂ','ㅄ','ㅅ','ㅆ','ㅇ','ㅈ','ㅊ','ㅋ','ㅌ','ㅍ','ㅎ'];
function sNorm(t){ return String(t||'').toLowerCase().replace(/[\s·\-_.,()\[\]{}\/\\:;'"`~!?@#$%^&*+=<>|·ㆍ“”‘’→↔]/g, ''); }
function sJamo(t){ let o=''; for(const ch of t){ const k = ch.charCodeAt(0)-0xAC00; if(k>=0 && k<11172){ o += _CHO[Math.floor(k/588)] + _JUNG[Math.floor((k%588)/28)] + _JONG[k%28]; } else o += ch; } return o; }
function sCho(t){ let o=''; for(const ch of t){ const k = ch.charCodeAt(0)-0xAC00; o += (k>=0 && k<11172) ? _CHO[Math.floor(k/588)] : ch; } return o; }
// q가 t 안 어딘가에 몇 글자 차이로 들어 있는지 (부분 문자열 편집 거리)
function sSubDist(q, t){
  const m = q.length; if(!m) return 0; let prev = new Array(m+1); for(let i=0;i<=m;i++) prev[i]=i; let best = m;
  for(let j=1;j<=t.length;j++){ const cur=[0]; for(let i=1;i<=m;i++){ cur[i] = Math.min(prev[i]+1, cur[i-1]+1, prev[i-1] + (q[i-1]===t[j-1]?0:1)); } if(cur[m]<best) best=cur[m]; prev=cur; }
  return best;
}
let _sIdx = null;
function sIndex(){
  if(_sIdx && _sIdx.n===cards.length) return _sIdx.list;
  const list = cards.map(c=>{ const core = (typeof withAuto==='function') ? withAuto(c, getCore(c)) : getCore(c);
    const t = sNorm(c.title); const e = sNorm(c.en);
    const body = sNorm([core.kw, core.mnem, c.def, core.one, (core.kb||[]).map(r=>r.join(' ')).join(' '), (c.features||[]).join(' ')].join(' '));
    return {c, core, t, e, tj: sJamo(t), ej: sJamo(e), tc: sCho(t), body}; });
  _sIdx = {n: cards.length, list}; return list;
}
function sSearch(raw){
  const q = sNorm(raw); if(!q) return [];
  const qj = sJamo(q); const onlyCho = /^[ㄱ-ㅎ]+$/.test(q);
  const tol = qj.length<=3 ? 0 : (qj.length<=7 ? 1 : (qj.length<=14 ? 2 : 3));
  const out = [];
  for(const x of sIndex()){
    let sc = 0, why = '';
    if(x.t===q) sc = 100;
    else if(x.t.startsWith(q)) sc = 90;
    else if(x.t.includes(q)) sc = 80;
    else if(x.e.includes(q)) sc = 70;
    else if(onlyCho && x.tc.includes(q)) { sc = 65; why = '초성'; }
    else if(x.body.includes(q)) { sc = 50; why = '키워드에 있음'; }
    else if(tol){ const d = Math.min(sSubDist(qj, x.tj), sSubDist(qj, x.ej)); if(d<=tol){ sc = 40 - d*5; why = '비슷한 말'; } }
    if(!sc) continue;
    if(x.c.type==='problem') sc -= 30;
    else if(x.core.kbTag) sc += 3;
    out.push({x, sc, why});
  }
  out.sort((a,b)=> b.sc-a.sc || a.x.c.title.length-b.x.c.title.length);
  return out.slice(0, 40);
}
function openSearch(){
  let ov = document.getElementById('searchOv');
  if(!ov){ ov = document.createElement('div'); ov.id='searchOv';
    ov.innerHTML = `<div id="searchBox"><div class="s-top"><input id="searchIn" type="search" placeholder="토픽·카드 검색 (띄어쓰기·오타 괜찮아요)" autocomplete="off"/><button onclick="closeSearch()">닫기</button></div><div id="searchRes"></div></div>`;
    ov.addEventListener('click', e=>{ if(e.target===ov) closeSearch(); });
    document.body.appendChild(ov);
    let _t=null; document.getElementById('searchIn').addEventListener('input', ()=>{ clearTimeout(_t); _t=setTimeout(renderSearch, 120); });
    document.getElementById('searchIn').addEventListener('keydown', e=>{ if(e.key==='Escape') closeSearch(); if(e.key==='Enter'){ const f=document.querySelector('#searchRes .s-item'); if(f) f.click(); } });
  }
  ov.classList.add('show'); const i = document.getElementById('searchIn'); i.focus(); i.select(); renderSearch();
}
function closeSearch(){ const ov = document.getElementById('searchOv'); if(ov) ov.classList.remove('show'); }
function renderSearch(){
  const v = document.getElementById('searchIn').value; const el = document.getElementById('searchRes');
  if(!sNorm(v)){ el.innerHTML = `<div class="s-hint">제목 · 영어 이름 · 핵심어 · 두음 · 정의로 찾아요. 초성(ㅂㅅㅍ)도 돼요.</div>`; return; }
  const r = sSearch(v);
  if(!r.length){ el.innerHTML = `<div class="s-hint">찾는 카드가 없어요. 조금 짧게 써 보세요.</div>`; return; }
  el.innerHTML = `<div class="s-hint">${r.length>=40?'40개 이상':r.length+'개'}</div>` + r.map(({x,why})=>{ const c=x.c;
    const ico = c.type==='problem' ? '📝 ' : ((c.type==='compare' || (x.core.cmp||[]).length) ? '🔀 ' : '');
    const sub = x.core.kw || c.def || x.core.one || '';
    return `<div class="s-item" onclick="pickSearch('${c.id}')"><div class="s-t">${ico}${esc(c.title)}<span class="s-sub">${esc(c.subject||'')}${c.imp?' · '+c.imp:''}</span>${why?`<span class="s-why">${why}</span>`:''}</div>${sub?`<div class="s-k">${esc(sub)}</div>`:''}</div>`; }).join('');
}
function pickSearch(id){
  closeSearch();
  if(appMode==='read'){ const el = document.getElementById('rc_'+id); if(el){ readJump(id); return; } }
  if(typeof flushNote==='function') flushNote();
  navPush({mode: appMode, y: window.scrollY});
  appMode = 'cards'; jumpToRelated(id); window.scrollTo(0,0); backBtn(true);
  const b = document.getElementById('backFab'); if(b) b.textContent = '← 돌아가기';
}
(function(){ const b = document.createElement('button'); b.id='searchFab'; b.title='검색'; b.textContent='🔍'; b.onclick=openSearch; document.body.appendChild(b);
  document.addEventListener('keydown', e=>{ if(e.key==='/' && !/INPUT|TEXTAREA/.test((document.activeElement||{}).tagName||'')){ e.preventDefault(); openSearch(); } }); })();
"""

PAIRS = [
    (DEF_OLD, DEF_NEW),
    ("</style>", CSS + "</style>"),
    ("\nloadCards();\nsetTimeout(()=>pullUpdate(false), 800);\n</script>", "\n" + JS + "\nloadCards();\nsetTimeout(()=>pullUpdate(false), 800);\n</script>"),
]
