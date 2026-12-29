# 파일명: grad_apply.py | @version 1.0.0 — index.html v2.2.0 → v3.0.0 (졸업식 모드 · 확대/축소 단추) 한 번 쓰는 고침 도구
# 쓰는 법: 저장소 맨 위에서  python -X utf8 frame_src/grad_apply.py
import io
P = 'index.html'
s = io.open(P, encoding='utf-8').read()
assert '@version 2.2.0' in s, '이미 고쳤거나 다른 판입니다'


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:70])
    s = s.replace(old, new)


# ── 버전 ──
rep('<!-- 파일명: index.html | @version 2.2.0 -->', '<!-- 파일명: index.html | @version 3.0.0 -->')
rep('<em class="ver">v2.2.0</em>', '<em class="ver">v3.0.0</em>')
rep("const APP_VER = 'v2.2.0'", "const APP_VER = 'v3.0.0'")

# ── CSS ──
CSS = r'''  /* v3.0.0 확대·축소 단추 */
  main { position: relative; }
  .zoomBar { position: absolute; top: 24px; right: 16px; display: flex; align-items: center; border: 1px solid var(--line); border-radius: 8px; background: var(--card); overflow: hidden; font-style: normal; }
  .zoomBar button { border: 0; background: none; color: var(--ink); width: 30px; height: 30px; font-size: 17px; font-weight: 700; cursor: pointer; padding: 0; }
  .zoomBar #zNow { width: 46px; font-size: 12px; border-left: 1px solid var(--line); border-right: 1px solid var(--line); }
  /* v3.0.0 졸업식 모드 — 남색·금색·아이보리(졸업식 프레임에 맞춤) */
  body.grad { --bg: #f6f2e8; --ink: #152f52; --sub: #5f6b80; --card: #fff; --accent: #152f52; --accent2: #9d6c29; --line: #dcd3bf; }
  body.grad .stage { aspect-ratio: 1 / 1; width: min(100%, 62vh); }
  body.grad .thumbs div, body.grad .slots button { aspect-ratio: 1 / 1; }
  body.grad .btn, body.grad .chips button { border-radius: 10px; }
  .glab { font-size: 14px; font-weight: 700; margin: 0 0 6px; }
  .ginp { display: block; width: 100%; padding: 11px 10px; border-radius: 10px; border: 1.5px solid var(--line); background: #fff; color: var(--ink); font-size: 22px; font-weight: 700; letter-spacing: .18em; text-align: center; font-style: normal; }
  .ginp:focus { outline: none; border-color: var(--accent); }
  .ginp::placeholder { font-size: 14px; font-weight: 500; letter-spacing: 0; color: var(--sub); }
  .gfull { display: block; width: 100%; margin-top: 12px; }
  .gmsg { margin: 8px 0 0; font-size: 14px; font-weight: 600; text-align: center; color: var(--accent2); min-height: 1.4em; }
  .gmsg.bad { color: #b6342b; }
  .gnote { display: flex; flex-direction: column; gap: 7px; font-size: 14px; color: var(--ink); }
  .gnote div { display: flex; gap: 8px; align-items: flex-start; }
  .gnote i { flex: 0 0 22px; height: 22px; border-radius: 5px; background: #f6ead2; color: #9d6c29; font-size: 13px; font-weight: 700; font-style: normal; display: flex; align-items: center; justify-content: center; }
  .gwho { display: flex; align-items: center; gap: 8px; }
  .gwho b { font-size: 17px; }
  .gwho span { color: var(--sub); font-size: 14px; margin-right: auto; }
  button.btn.gsm { flex: 0 0 auto; width: auto; padding: 7px 12px; font-size: 14px; }
  .gpick { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin-top: 12px; }
  .gpick .it { border: 1.5px solid var(--line); border-radius: 10px; padding: 6px; background: #fff; display: flex; flex-direction: column; gap: 6px; min-height: 150px; }
  .gpick .it.sel { border-color: #9d6c29; background: #f6ead2; }
  .gpick .it img { width: 100%; height: 176px; object-fit: contain; display: block; background: #efeadd; border-radius: 4px; }
  .gpick .it.add { border-style: dashed; align-items: center; justify-content: center; color: var(--sub); font-weight: 600; font-size: 14px; text-align: center; cursor: pointer; }
  .gstep { display: flex; align-items: center; border: 1.5px solid var(--accent); border-radius: 8px; overflow: hidden; background: #fff; }
  .gstep button { border: 0; background: none; color: var(--ink); flex: 1; height: 40px; font-size: 20px; font-weight: 700; cursor: pointer; }
  .gstep button:disabled { opacity: .3; }
  .gstep b { flex: 1; text-align: center; font-size: 17px; border-left: 1.5px solid var(--accent); border-right: 1.5px solid var(--accent); line-height: 40px; }
  .gdel { border: 0; background: none; color: var(--sub); font-size: 13px; text-decoration: underline; cursor: pointer; padding: 2px; }
  .gsum { display: flex; align-items: center; justify-content: space-between; background: var(--accent); color: #fff; border-radius: 10px; padding: 11px 14px; font-weight: 700; margin-top: 12px; }
  .gsum em { font-style: normal; font-size: 19px; }
  .gstamp { font-size: 13px; color: var(--sub); text-align: center; margin: 6px 0 0; min-height: 1.3em; }
  #gDlg { position: fixed; inset: 0; z-index: 300; background: rgba(15, 25, 45, .5); display: flex; align-items: center; justify-content: center; padding: 20px; }
  #gDlg .box { background: #fff; color: #152f52; border-radius: 12px; padding: 20px 18px 16px; max-width: 340px; width: 100%; font-size: 16px; line-height: 1.5; }
  #gDlg .row { margin-top: 16px; }
  #gToast { position: fixed; left: 50%; bottom: 28px; transform: translateX(-50%); z-index: 310; background: #152f52; color: #fff; border-radius: 10px; padding: 10px 16px; font-size: 14px; font-weight: 600; max-width: 90vw; }
'''
rep('  [hidden] { display: none !important; }\n</style>', CSS + '  [hidden] { display: none !important; }\n</style>')

# ── HTML ──
H1 = '''<em class="ver">v3.0.0</em></h1>'''
TOP = H1 + r'''
  <div class="zoomBar" aria-label="화면 확대 축소"><button type="button" id="zOut" aria-label="작게">−</button><button type="button" id="zNow" aria-label="100%로">100%</button><button type="button" id="zIn" aria-label="크게">+</button></div>

  <section id="gradLogin" class="card" hidden>
    <p class="glab">학번</p>
    <input class="ginp" id="gSid" type="text" inputmode="numeric" maxlength="4" autocomplete="off" placeholder="네 자리 (예: 3107)">
    <p class="glab" style="margin-top:14px">학생 코드</p>
    <input class="ginp" id="gCode" type="text" maxlength="12" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="혜원핏에 들어갈 때 쓰는 코드">
    <p class="hint" style="text-align:left">코드를 잊었으면 담임 선생님께 물어봐요.</p>
    <button class="btn primary gfull" id="gEnter" type="button">들어가기</button>
    <p class="gmsg bad" id="gLoginMsg"></p>
  </section>
  <section id="gradMe" class="card" hidden>
    <div class="gwho"><b id="gName"></b><span id="gCnt"></span><button class="btn gsm" id="gOut" type="button">나가기</button></div>
    <div id="gMine">
      <div class="gpick" id="gGrid"></div>
      <div class="gsum"><span>고른 사진</span><em id="gSum"></em></div>
      <p class="hint" id="gHint" style="margin-top:8px"></p>
      <p class="gstamp" id="gStamp"></p>
    </div>
    <button class="btn gfull" id="gToMine" type="button" hidden>내 사진 보기</button>
  </section>'''
rep(H1, TOP)
rep('''      <b>🔒 사진은 서버에 저장되지 않아요</b>
      <span>찍은 사진은''', '''      <div class="gnote" id="gradNote" hidden></div>
      <b id="noSrv">🔒 사진은 서버에 저장되지 않아요</b>
      <span id="noSrvTxt">찍은 사진은''')
rep('''    <video id="filmVid" controls playsinline hidden></video>
    <div class="qrbox">''', '''    <video id="filmVid" controls playsinline hidden></video>
    <div id="gradUp" hidden style="margin-bottom:14px">
      <button class="btn primary gfull" id="gUpBtn" type="button" style="margin-top:0">올리기</button>
      <p class="gmsg" id="gUpMsg"></p>
      <button class="btn gfull" id="gToMe" type="button" hidden>내 사진 보기</button>
    </div>
    <div class="qrbox">''')

# ── JS: 모양을 바꿀 수 있게 ──
rep('  const W = 700, H = 1036, SHOTS = 4, COUNT = 3;', '  let W = 700, H = 1036;   // 졸업식 모드에서는 정사각(700×700)으로 바뀐다\n  const SHOTS = 4, COUNT = 3;\n  let GRAD = null, gradView = \'\';   // 졸업식 모드 설정(schedule.json 의 grad)과 지금 화면')
rep('''    c.width = SW; c.height = SH;
    const g = c.getContext('2d');
    g.fillStyle = theme.bg; g.fillRect(0, 0, SW, SH);
    const ar = CW / CH, PAD = 6;''', '''    const L = theme.L || L0, CW = L.cw, CH = L.ch, WIN_X = L.xs, WIN_Y = L.ys;   // 졸업식 프레임은 엽서(1200×1776) · 정사각 칸
    c.width = L.w; c.height = L.h;
    const g = c.getContext('2d');
    g.fillStyle = theme.bg; g.fillRect(0, 0, L.w, L.h);
    const ar = CW / CH, PAD = 6;''')
rep("g.fillStyle = 'rgba(0,0,0,.25)'; g.font = `700 160px ${FONT}`;", "g.fillStyle = 'rgba(0,0,0,.25)'; g.font = `700 ${Math.round(CW * .34)}px ${FONT}`;")
rep('''    g.drawImage(theme.img, 0, 0, SW, SH);
    if (withDate) {''', '''    g.drawImage(theme.img, 0, 0, L.w, L.h);
    if (theme.L) {   // 졸업식 프레임: 날짜는 늘 찍는 날 날짜, 저작권 띠는 없다
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = theme.dateColor;
      g.font = `700 49px ${FONT}`; g.fillText(todayKST(), 600, 1650);
      return c;
    }
    if (withDate) {''')
rep("  const WIN_X = [63, 552], WIN_Y = [77, 789];   // 투명 칸 왼쪽·위 좌표 (칸 크기는 CW × CH)",
    "  const WIN_X = [63, 552], WIN_Y = [77, 789];   // 투명 칸 왼쪽·위 좌표 (칸 크기는 CW × CH)\n  const L0 = { w: SW, h: SH, xs: WIN_X, ys: WIN_Y, cw: CW, ch: CH };")
rep('  const frameReady = Promise.all(THEMES.map((t) => t.ready));\n  let theme = THEMES[0], withDate = true;',
    '  let frameReady = Promise.all(THEMES.map((t) => t.ready));\n  let theme = THEMES[0], withDate = true, curThemes = THEMES;')
rep('''  document.querySelectorAll('.themeChips').forEach((box) => THEMES.forEach((t) => {
    const b = document.createElement('button'); b.type = 'button'; b.dataset.id = t.id; b.textContent = t.name;
    b.onclick = () => { theme = t; applyStyle(); };
    box.appendChild(b);
  }));''', '''  function buildChips() {
    document.querySelectorAll('.themeChips').forEach((box) => { box.innerHTML = ''; curThemes.forEach((t) => {
      const b = document.createElement('button'); b.type = 'button'; b.dataset.id = t.id; b.textContent = t.name;
      b.onclick = () => { theme = t; applyStyle(); };
      box.appendChild(b);
    }); });
  }
  buildChips();''')
rep("    THEMES.forEach((t) => { theme = t; out.push(composeStrip().toDataURL('image/jpeg', .85)); });",
    "    curThemes.forEach((t) => { theme = t; out.push(composeStrip().toDataURL('image/jpeg', .85)); });")
rep('''        const c = document.createElement('canvas'); c.width = 233; c.height = 345;
        const g = c.getContext('2d'), ar = 466 / 690;''', '''        const sh2 = GRAD ? 233 : 345;
        const c = document.createElement('canvas'); c.width = 233; c.height = sh2;
        const g = c.getContext('2d'), ar = 233 / sh2;''')
rep('g.drawImage(bm, (bm.width - sw) / 2, (bm.height - sh) / 2, sw, sh, 0, 0, 233, 345);', 'g.drawImage(bm, (bm.width - sw) / 2, (bm.height - sh) / 2, sw, sh, 0, 0, 233, sh2);')
rep('''    stopCamera();
    startHost();
  }''', '''    stopCamera();
    if (GRAD) gradOnResult(); else startHost();
  }''')
rep("      if (open && wasOpen !== true && state.mode === 'shoot') startCamera();", "      if (open && wasOpen !== true && state.mode === 'shoot' && canCam()) startCamera();")
rep('''        if (DAILY) for (let k = 0; k < 2; k++) OPEN_WINDOWS.push({ date: ymd(new Date(kstNow().getTime() + k * 864e5)), from: j.daily.from, to: j.daily.to });''',
    '''        if (DAILY) for (let k = 0; k < 2; k++) OPEN_WINDOWS.push({ date: ymd(new Date(kstNow().getTime() + k * 864e5)), from: j.daily.from, to: j.daily.to });
        // "grad": 졸업식 모드 — 기간 안이면 학번+학생코드로 들어와 찍고 올린다(시험: ?grad=1)
        if (!GRAD && j.grad) {
          const gc = Object.assign({}, j.grad), dd = ymd(kstNow());
          if (LOCALHOST && QS.get('api')) gc.api = QS.get('api');
          if (gc.api && (QS.get('grad') === '1' || (gc.from && gc.to && dd >= gc.from && dd <= gc.to))) enterGrad(gc);
        }''')

# ── JS: 졸업식 모드 + 확대·축소 ──
JS = r'''  // ---------- 졸업식 모드 (v3.0.0) ----------
  // 학번+학생코드로 들어와 네 컷을 찍고 «올리기» → 학교 계정 사진 창고에 저장 → 교무실 앞 태블릿(print.html)에서 한 사람 2장을 뽑는다.
  const QS = new URLSearchParams(location.search), LOCALHOST = /^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  const GL = { w: 1200, h: 1776, xs: [48, 624], ys: [252, 828], cw: 528, ch: 528 };
  const GRAD_THEMES = [
    { id: 'grad1', name: '겨울 졸업장',   bg: '#FBF6E9', dateColor: '#9D6C29', L: GL },
    { id: 'grad2', name: '수채화 꽃다발', bg: '#FFF8F5', dateColor: '#8B5476', L: GL },
    { id: 'grad3', name: '졸업 스티커',   bg: '#FFF4D9', dateColor: '#B6342B', L: GL },
    { id: 'grad4', name: '필름 앨범',     bg: '#262322', dateColor: '#F9B851', L: GL },
  ];
  const G = { sid: '', code: '', st: null, thumbs: new Map(), picks: {}, timer: 0 };
  const canCam = () => !GRAD || gradView === 'booth';
  async function gapi(q) {
    q.sid = G.sid; q.code = G.code;
    try {
      const r = await fetch(GRAD.api, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(q) });
      return await r.json();
    } catch (e) { return { ok: false, msg: '연결이 안 돼요. 와이파이를 확인하고 다시 해 주세요.' }; }
  }
  // 브라우저 기본 팝업 대신 화면 안 대화상자
  function uiConfirm(msg, okText) {
    return new Promise((res) => {
      const d = document.createElement('div'); d.id = 'gDlg';
      d.innerHTML = '<div class="box" role="dialog" aria-modal="true"><div class="m"></div><div class="row"><button class="btn" type="button">취소</button><button class="btn primary" type="button"></button></div></div>';
      d.querySelector('.m').textContent = msg;
      const [no, yes] = d.querySelectorAll('button'); yes.textContent = okText || '확인';
      const done = (v) => { document.removeEventListener('keydown', key); d.remove(); res(v); };
      const key = (e) => { if (e.key === 'Escape') done(false); if (e.key === 'Enter') done(true); };
      no.onclick = () => done(false); yes.onclick = () => done(true); document.addEventListener('keydown', key);
      document.body.appendChild(d); yes.focus();
    });
  }
  let toastT = 0;
  function toast(msg) {
    let t = $('gToast'); if (!t) { t = document.createElement('div'); t.id = 'gToast'; document.body.appendChild(t); }
    t.textContent = msg; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { t.hidden = true; }, 2600);
  }
  const dayText = (d) => (/^\d{4}-\d{2}-\d{2}$/.test(d || '') ? `${+d.slice(5, 7)}월 ${+d.slice(8)}일` : '행사가 끝난 뒤');
  function paintGradNote() {
    const st = G.st || {}, q = st.quota || GRAD.quota || 2, mx = st.maxPhotos || 4, del = st.deleteOn || GRAD.deleteOn;
    $('gradNote').innerHTML = `<div><i>1</i><span>네 컷을 찍고 <b>올리기</b>를 눌러요. (${mx}장까지)</span></div><div><i>2</i><span>교무실 앞 태블릿에서 <b>한 사람 ${q}장</b>을 뽑아요.</span></div><div><i>3</i><span>올린 사진은 학교 계정에만 두고 <b>${dayText(del)}에 모두 지워요.</b></span></div>`;
    $('gradNote').hidden = false;
  }
  function enterGrad(gc) {
    GRAD = gc; document.body.classList.add('grad');
    GRAD_THEMES.forEach((t) => { t.img = new Image(); t.ready = new Promise((r) => { t.img.onload = r; t.img.onerror = r; }); t.img.src = 'frames/' + t.id + '.png'; });
    frameReady = Promise.all(GRAD_THEMES.map((t) => t.ready));
    curThemes = GRAD_THEMES; theme = GRAD_THEMES[0]; withDate = true; enSamples = null;
    H = 700; cam.height = 700; $('miniStrip').height = 400;
    document.querySelectorAll('.dateBtn').forEach((b) => { b.hidden = true; });
    ht.firstChild.textContent = gc.title || '졸업식';
    $('noSrv').hidden = true; $('noSrvTxt').hidden = true; paintGradNote();
    document.querySelector('.qrbox').hidden = true; $('fsBtn').parentElement.hidden = true; $('gradUp').hidden = false;
    document.querySelector('.en-xmas').textContent = gc.title || '';
    buildChips(); applyStyle();
    showGrad('login');
    let saved = null; try { saved = JSON.parse(sessionStorage.getItem('fourcut.grad') || 'null'); } catch (e) { /* 저장소를 못 쓰는 경우 */ }
    if (saved && saved.sid) { $('gSid').value = saved.sid; $('gCode').value = saved.code || ''; gradLogin(); }
  }
  function showGrad(v) {
    gradView = v;
    $('gradLogin').hidden = v !== 'login'; $('gradMe').hidden = v === 'login'; $('gMine').hidden = v !== 'me';
    if (v === 'booth') { $('retakeBtn').click(); }
    else { $('resultSec').classList.remove('on'); $('boothSec').hidden = true; discardRec(); stopCamera(); }
    paintMe(); window.scrollTo(0, 0);
  }
  function setSt(r) {
    G.st = r; G.picks = {};
    r.photos.forEach((p) => { if (r.picks && r.picks[p.id] > 0) G.picks[p.id] = r.picks[p.id]; });
    paintGradNote();
  }
  const pickSum = () => Object.values(G.picks).reduce((a, b) => a + b, 0);
  function paintMe() {
    const st = G.st; if (!st) return;
    $('gName').textContent = `${st.sid} ${st.name}`;
    $('gCnt').textContent = `올린 사진 ${st.photos.length} / ${st.maxPhotos}장`;
    $('gToMine').hidden = gradView !== 'booth' || !st.photos.length;
    if (gradView !== 'me') return;
    const sum = pickSum(), box = $('gGrid'); box.innerHTML = '';
    st.photos.forEach((p) => {
      const n = G.picks[p.id] || 0, it = document.createElement('div'); it.className = 'it' + (n ? ' sel' : '');
      const im = document.createElement('img'); im.alt = '올린 네 컷'; if (G.thumbs.has(p.id)) im.src = G.thumbs.get(p.id); im.dataset.id = p.id;
      const stp = document.createElement('div'); stp.className = 'gstep';
      const mk = (t, d, off) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.disabled = off; b.setAttribute('aria-label', d > 0 ? '한 장 더' : '한 장 빼기');
        b.onclick = () => { const v = (G.picks[p.id] || 0) + d; if (v > 0) G.picks[p.id] = v; else delete G.picks[p.id]; paintMe(); savePicks(); }; return b; };
      const cnt = document.createElement('b'); cnt.textContent = n;
      stp.append(mk('−', -1, n < 1), cnt, mk('+', 1, sum >= st.left));
      const del = document.createElement('button'); del.type = 'button'; del.className = 'gdel'; del.textContent = '이 사진 지우기';
      del.onclick = async () => {
        if (!(await uiConfirm('이 사진을 지울까요? 지우면 되돌릴 수 없어요.', '지우기'))) return;
        const r = await gapi({ op: 'remove', id: p.id });
        if (!r.ok) { toast(r.msg); return; }
        G.thumbs.delete(p.id); setSt(r); paintMe(); toast('지웠어요.');
      };
      it.append(im, stp, del); box.appendChild(it);
    });
    const add = document.createElement('div'); add.className = 'it add';
    if (st.photos.length < st.maxPhotos) { add.innerHTML = '네 컷<br>한 장 더 찍기'; add.onclick = () => showGrad('booth'); }
    else { add.innerHTML = `${st.maxPhotos}장을 다 올렸어요.<br>지우면 더 올릴 수 있어요.`; add.style.cursor = 'default'; }
    box.appendChild(add);
    $('gSum').textContent = st.left > 0 ? `${sum} / ${st.left}장` : '다 뽑았어요';
    $('gHint').textContent = st.left > 0 ? '교무실 앞 태블릿에 학번과 코드를 넣으면 고른 사진이 바로 떠요. 거기서 바꿔도 돼요.' : `이미 ${st.printed}장을 뽑았어요. 사진이 잘못 나왔으면 선생님께 말해요.`;
    if (!$('gStamp').textContent && st.pickedAt) $('gStamp').textContent = '마지막 저장 · ' + st.pickedAt;
    loadThumbs();
  }
  let thumbBusy = false;
  async function loadThumbs() {
    if (thumbBusy || !G.st) return; thumbBusy = true;
    for (const p of G.st.photos.slice()) {
      if (G.thumbs.has(p.id)) continue;
      const r = await gapi({ op: 'photo', id: p.id, size: 'thumb' });
      if (!r.ok || !G.sid) break;
      G.thumbs.set(p.id, `data:${r.mime || 'image/jpeg'};base64,${r.b64}`);
      const im = document.querySelector(`#gGrid img[data-id="${p.id}"]`); if (im) im.src = G.thumbs.get(p.id);
    }
    thumbBusy = false;
  }
  function savePicks() {
    clearTimeout(G.timer); $('gStamp').textContent = '저장하는 중…';
    G.timer = setTimeout(async () => {
      const r = await gapi({ op: 'pick', picks: G.picks, from: 'phone' });
      if (!r.ok) { $('gStamp').textContent = r.msg; return; }
      G.st = r; $('gStamp').textContent = '저장됨 · ' + r.savedAt;
    }, 600);
  }
  async function gradLogin() {
    const sid = $('gSid').value.trim(), code = $('gCode').value.replace(/\s/g, '').toUpperCase(), msg = $('gLoginMsg'), btn = $('gEnter');
    if (!/^\d{4}$/.test(sid)) { msg.textContent = '학번 네 자리를 넣어 주세요.'; return; }
    if (code.length < 4) { msg.textContent = '학생 코드를 넣어 주세요.'; return; }
    btn.disabled = true; btn.textContent = '확인하는 중…'; msg.textContent = '';
    G.sid = sid; G.code = code;
    const r = await gapi({ op: 'login' });
    btn.disabled = false; btn.textContent = '들어가기';
    if (!r.ok) { G.sid = ''; G.code = ''; msg.textContent = r.msg; return; }
    try { sessionStorage.setItem('fourcut.grad', JSON.stringify({ sid, code })); } catch (e) { /* 저장소를 못 쓰는 경우 */ }
    $('gStamp').textContent = ''; setSt(r); showGrad(r.photos.length ? 'me' : 'booth');
  }
  function gradLogout() {
    try { sessionStorage.removeItem('fourcut.grad'); } catch (e) { /* 저장소를 못 쓰는 경우 */ }
    clearTimeout(G.timer); G.sid = ''; G.code = ''; G.st = null; G.picks = {}; G.thumbs.clear();
    $('gSid').value = ''; $('gCode').value = ''; $('gLoginMsg').textContent = ''; showGrad('login');
  }
  function gradOnResult() {
    const st = G.st, full = st && st.photos.length >= st.maxPhotos, btn = $('gUpBtn');
    btn.disabled = !!full; btn.textContent = '올리기';
    $('gUpMsg').className = 'gmsg'; $('gUpMsg').textContent = full ? `${st.maxPhotos}장을 다 올렸어요. «내 사진»에서 하나 지우면 올릴 수 있어요.` : '';
    $('gToMe').hidden = !(st && st.photos.length);
  }
  async function gradUpload() {
    const btn = $('gUpBtn'), msg = $('gUpMsg');
    btn.disabled = true; btn.textContent = '올리는 중…'; msg.className = 'gmsg'; msg.textContent = '';
    const strip = state.strip;
    const blob = await new Promise((r) => strip.toBlob(r, 'image/jpeg', 0.9));
    const b64 = await new Promise((r) => { const fr = new FileReader(); fr.onload = () => r(String(fr.result).split(',')[1]); fr.readAsDataURL(blob); });
    const r = await gapi({ op: 'upload', b64, frame: theme.id });
    if (!r.ok) { btn.disabled = false; btn.textContent = '올리기'; msg.className = 'gmsg bad'; msg.textContent = r.msg; return; }
    const tc = document.createElement('canvas'); tc.width = 300; tc.height = 444; tc.getContext('2d').drawImage(strip, 0, 0, 300, 444);
    G.thumbs.set(r.newId, tc.toDataURL('image/jpeg', 0.8));
    setSt(r); btn.textContent = '올렸어요';
    msg.textContent = `올림 · ${r.savedAt} · 올린 사진 ${r.photos.length} / ${r.maxPhotos}장`; $('gToMe').hidden = false; paintMe();
  }
  $('gEnter').onclick = gradLogin; $('gOut').onclick = gradLogout; $('gUpBtn').onclick = gradUpload;
  $('gToMe').onclick = () => showGrad('me'); $('gToMine').onclick = () => showGrad('me');
  $('gSid').addEventListener('input', () => { if ($('gSid').value.length >= 4) $('gCode').focus(); });
  $('gCode').addEventListener('keydown', (e) => { if (e.key === 'Enter') gradLogin(); });

  // ---------- 확대·축소 (v3.0.0) ----------
  { const ZS = [70, 80, 90, 100, 110, 125, 140, 160]; let z = 100;
    try { z = Number(localStorage.getItem('fourcut.zoom')) || 100; } catch (e) { /* 저장소를 못 쓰는 경우 */ }
    if (!ZS.includes(z)) z = 100;
    const ap = () => { document.body.style.zoom = z / 100; $('zNow').textContent = z + '%'; try { localStorage.setItem('fourcut.zoom', String(z)); } catch (e) { /* 저장소를 못 쓰는 경우 */ } };
    $('zOut').onclick = () => { const i = ZS.indexOf(z); if (i > 0) { z = ZS[i - 1]; ap(); } };
    $('zIn').onclick = () => { const i = ZS.indexOf(z); if (i < ZS.length - 1) { z = ZS[i + 1]; ap(); } };
    $('zNow').onclick = () => { z = 100; ap(); };
    ap(); }

  window.__booth = { state };  // 테스트용'''
rep('  window.__booth = { state };  // 테스트용', JS)
io.open(P, 'w', encoding='utf-8', newline='\n').write(s)
print('index.html v3.0.0 로 고침', len(s))
