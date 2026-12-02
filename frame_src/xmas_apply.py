import os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'index.html')
s = open(P, encoding='utf8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

for n in ['xmasred', 'snow', 'tree']:
    shutil.copy(os.path.join(ROOT, 'frame_src', 'frame_%s.png' % n), os.path.join(ROOT, 'frames', n + '.png'))

# 1) 12월 테마 4종
s = re.sub(r"  const THEMES = \[\n.*?\n  \];\n", """  const THEMES = [
    { id: 'xmasred', name: '크리스마스 레드', bg: '#b3202e', mark: 'rgb(246,205,205)', dateColor: '#b3202e', dateY: 1852 },
    { id: 'snow',    name: '화이트 스노우',   bg: '#eef6ff', mark: 'rgb(140,180,220)', dateColor: '#d62839', dateY: 1852 },
    { id: 'tree',    name: '트리 그린',       bg: '#0f3d2a', mark: 'rgb(212,166,64)',  dateColor: '#b3202e', dateY: 1852 },
    { id: 'winter',  name: '초겨울 밤',       bg: '#1c3570', mark: 'rgb(150,175,225)', dateColor: '#c0392b', dateY: 1852 },
  ];
""", s, count=1, flags=re.S)
assert "id: 'xmasred'" in s

# 2) 입장 QR 화면: 테마 4가지 예시를 번갈아 보여 준다 (예시 그림의 4칸을 잘라 각 테마로 합성)
rep("  function openEntry() {\n    $('enLogo').src = LOGO_SRC; $('enSample').src = SAMPLE_SRC;",
"""  let enSamples = null, enTimer = 0;
  async function makeSamples() {
    await frameReady;
    try { await document.fonts.load("italic 700 20px 'BithumbGothicOriginal'"); } catch (e) { /* 기본 글꼴 */ }
    const src = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.src = SAMPLE_SRC; });
    const k = src.width / SW, cuts = [];
    for (let i = 0; i < 4; i++) {
      const x = WIN_X[i % 2] + 9, y = WIN_Y[Math.floor(i / 2)] + 9, w = CW - 18, h = CH - 18;
      const c = document.createElement('canvas'); c.width = Math.round(w * k * 2); c.height = Math.round(h * k * 2);
      c.getContext('2d').drawImage(src, x * k, y * k, w * k, h * k, 0, 0, c.width, c.height); cuts.push(c);
    }
    const keepP = state.photos, keepT = theme, keepD = withDate, out = [];
    state.photos = cuts; withDate = true;
    THEMES.forEach((t) => { theme = t; out.push(composeStrip().toDataURL('image/jpeg', .85)); });
    state.photos = keepP; theme = keepT; withDate = keepD;
    return out;
  }
  function openEntry() {
    $('enLogo').src = LOGO_SRC; $('enSample').src = SAMPLE_SRC;
    (async () => {
      if (!enSamples) enSamples = await makeSamples();
      let n = 0; $('enSample').src = enSamples[0];
      clearInterval(enTimer); enTimer = setInterval(() => { n = (n + 1) % enSamples.length; $('enSample').src = enSamples[n]; }, 3000);
    })();""")
rep("  function closeEntry() {\n", "  function closeEntry() {\n    clearInterval(enTimer);\n")

# 3) 입장 QR · 공유 전체화면: 겨울 밤 + 내리는 눈
rep("  #entryView { position: fixed; inset: 0; z-index: 200; background: #0b1410;",
    "  #entryView { position: fixed; inset: 0; z-index: 200; background: linear-gradient(180deg, #0d1a3f 0%, #1c3570 70%, #2c4c93 100%); overflow: hidden;")
rep("  #fsView { position: fixed; inset: 0; z-index: 200; background: #0b1410;",
    "  #fsView { position: fixed; inset: 0; z-index: 200; background: linear-gradient(180deg, #0d1a3f 0%, #1c3570 70%, #2c4c93 100%); overflow: hidden;")
rep("  #entryView[hidden] { display: none !important; }\n", """  #entryView[hidden] { display: none !important; }
  #entryView::before, #entryView::after, #fsView::before, #fsView::after { content: ""; position: absolute; inset: -100vh 0 0 0; pointer-events: none; z-index: 0;
    background-image: radial-gradient(3px 3px at 20px 30px, #fff 50%, transparent 51%), radial-gradient(2px 2px at 90px 140px, rgba(255,255,255,.8) 50%, transparent 51%),
      radial-gradient(4px 4px at 160px 60px, rgba(255,255,255,.9) 50%, transparent 51%), radial-gradient(2px 2px at 230px 190px, #fff 50%, transparent 51%);
    background-size: 260px 220px; animation: enSnow 14s linear infinite; opacity: .75; }
  #entryView::after, #fsView::after { background-size: 380px 330px; animation-duration: 22s; opacity: .45; }
  @keyframes enSnow { to { transform: translateY(100vh); } }
  @media (prefers-reduced-motion: reduce) { #entryView::before, #entryView::after, #fsView::before, #fsView::after { animation: none; inset: 0; } }
  #entryView > *, #fsView > * { position: relative; z-index: 1; }
  #entryView > #entryClose, #fsView > #fsClose { position: absolute; z-index: 2; }
  #entryView .en-foot { position: absolute; }
""")
rep("  #entryView small { font-size: clamp(12px, 2.2vh, 22px); font-weight: 700; color: #5fd08a;",
    "  #entryView small { font-size: clamp(12px, 2.2vh, 22px); font-weight: 700; color: #ffd86b;")
rep("  #entryView .en-note { margin: 0; font-size: clamp(13px, 2.4vh, 24px); color: #b9cbbf; }",
    "  #entryView .en-note { margin: 0; font-size: clamp(13px, 2.4vh, 24px); color: #c9d6f2; }")
rep("color: #7f9488; }", "color: #9fb2da; }")
rep("<h2>혜원 네 컷</h2>", "<h2>혜원 네 컷</h2>\n      <p class=\"en-xmas\">❄ Merry Christmas & Happy New Year ❄</p>")
rep("  #entryView ol b { color: #ffd166; }", "  #entryView ol b { color: #ffd166; }\n  #entryView .en-xmas { margin: 0; font-size: clamp(14px, 3vh, 32px); font-weight: 700; font-style: italic; color: #ff9aa8; letter-spacing: .5px; }")
open(P, 'w', encoding='utf8').write(s)
print('ok')
