import re, os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '1127', 'index.html')
s = open(P, encoding='utf8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

# 1) 프레임: 이미지 4장(파일) + 테마 정의
s = re.sub(r"  const FRAME_SRC = 'data:image/png;base64,[A-Za-z0-9+/=]+';\n", "", s, count=1)
rep("  const frameImg = new Image(); const frameReady = new Promise((r) => { frameImg.onload = r; frameImg.onerror = r; }); frameImg.src = FRAME_SRC;\n",
"""  // 테마 4가지 (프레임 이미지는 frames/ 폴더, 사진 칸 위치는 모두 같다). 날짜는 프레임에 없고 «오늘 날짜 넣기»를 켜면 그려 넣는다.
  const THEMES = [
    { id: 'maple',  name: '단풍',      bg: '#ffeacb', mark: 'rgb(205,150,106)', dateColor: '#b5412a', dateY: 1830, dot: '#e0762b' },
    { id: 'film',   name: '흑백 필름', bg: '#1b1b1d', mark: 'rgb(150,150,154)', dateColor: '#f5c518', dateY: 1792, dot: '#2a2a2c' },
    { id: 'pastel', name: '파스텔',    bg: '#dff5e8', mark: 'rgb(150,170,200)', dateColor: '#e0508a', dateY: 1852, dot: '#ff9ec4' },
    { id: 'winter', name: '초겨울 밤', bg: '#1c3570', mark: 'rgb(150,175,225)', dateColor: '#c0392b', dateY: 1852, dot: '#1c3570' },
  ];
  THEMES.forEach((t) => { t.img = new Image(); t.ready = new Promise((r) => { t.img.onload = r; t.img.onerror = r; }); t.img.src = 'frames/' + t.id + '.png'; });
  const frameReady = Promise.all(THEMES.map((t) => t.ready));
  let theme = THEMES[0], withDate = false;
  const todayKST = () => { const d = new Date(Date.now() + 9 * 3600 * 1000); return `${d.getUTCFullYear()}. ${d.getUTCMonth() + 1}. ${d.getUTCDate()}.`; };
""")
rep("g.fillStyle = '#ffeacb'; g.fillRect(0, 0, SW, SH);", "g.fillStyle = theme.bg; g.fillRect(0, 0, SW, SH);")
rep("g.drawImage(frameImg, 0, 0, SW, SH);", """g.drawImage(theme.img, 0, 0, SW, SH);
    if (withDate) {
      g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = theme.dateColor;
      g.font = `italic 700 40px 'BithumbGothicOriginal', ${FONT}`; g.fillText(todayKST(), 540, theme.dateY);
    }""")
rep("g.fillStyle = 'rgb(205,150,106)';", "g.fillStyle = theme.mark;")

# 2) 화면: 촬영 화면 + 결과 화면에 같은 선택 줄
html = '<div class="row styleRow"><label class="t">테마</label><div class="row chips themeChips"></div><button class="btn dateBtn" type="button">📅 오늘 날짜 넣기</button></div>'
rep('''      <div class="row" hidden>
        <label class="t">테마</label>
        <div class="row" id="swatches"></div>
      </div>''', '      ' + html + '\n      <div class="row" hidden><div class="row" id="swatches"></div></div>')
rep('''    <div class="row" style="margin-bottom:12px">
      <button class="btn primary" id="fsBtn"''', '    ' + html + '''
    <div class="row" style="margin-bottom:12px">
      <button class="btn primary" id="fsBtn"''')

# 3) 동작
rep("  // ---------- UI ----------\n", """  // ---------- UI ----------
  async function applyStyle() {
    document.querySelectorAll('.themeChips').forEach((box) => [...box.children].forEach((b) => b.classList.toggle('on', b.dataset.id === theme.id)));
    document.querySelectorAll('.dateBtn').forEach((b) => { b.classList.toggle('on', withDate); b.textContent = withDate ? '📅 날짜 빼기' : '📅 오늘 날짜 넣기'; });
    if ($('resultSec').classList.contains('on') && state.photos.length) { await buildStrip(); showResult(); }
  }
  document.querySelectorAll('.themeChips').forEach((box) => THEMES.forEach((t) => {
    const b = document.createElement('button'); b.type = 'button'; b.dataset.id = t.id; b.textContent = t.name;
    b.onclick = () => { theme = t; applyStyle(); };
    box.appendChild(b);
  }));
  document.querySelectorAll('.dateBtn').forEach((b) => { b.onclick = () => { withDate = !withDate; applyStyle(); }; });
  applyStyle();
""")
rep("  #mascots button {", "  .styleRow { margin-bottom: 10px; align-items: center; }\n  .dateBtn.on { background: var(--accent); border-color: var(--accent); color: #fff; font-weight: 700; }\n  #mascots button {")
open(P, 'w', encoding='utf8').write(s)
print('ok', len(s))
