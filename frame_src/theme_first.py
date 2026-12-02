import os
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'index.html')
s = open(P, encoding='utf8').read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80])
    s = s.replace(a, b)

ROW = '<div class="row styleRow"><label class="t">테마</label><div class="row chips themeChips"></div><button class="btn dateBtn" type="button">📅 오늘 날짜 넣기</button></div>'
# 촬영 화면 아래쪽 카드의 테마 줄은 빼고, 맨 위(안내 카드 바로 아래)에 미리보기와 함께 둔다
rep('      ' + ROW + '\n      <div class="row" hidden><div class="row" id="swatches"></div></div>',
    '      <div class="row" hidden><div class="row" id="swatches"></div></div>')
rep('''    <div class="card">
      <div class="row">
        <button class="btn on" id="modeShoot"''', '''    <div class="card themeCard">
      <div class="themeTop">
        <div class="themePick">
          ''' + ROW + '''
          <p class="hint">테마를 먼저 고르고 찍어요. 옆에 완성 모양이 바로 보여요.</p>
        </div>
        <canvas id="miniStrip" width="270" height="480" aria-label="테마 미리보기"></canvas>
      </div>
    </div>
    <div class="card">
      <div class="row">
        <button class="btn on" id="modeShoot"''')
rep("  .styleRow { margin-bottom: 10px; align-items: center; }",
    "  .styleRow { margin-bottom: 10px; align-items: center; }\n"
    "  .themeTop { display: flex; gap: 12px; align-items: center; }\n"
    "  .themePick { flex: 1 1 auto; min-width: 0; }\n"
    "  .themePick .styleRow { margin-bottom: 4px; }\n"
    "  #miniStrip { flex: 0 0 auto; width: 104px; height: auto; border-radius: 6px; box-shadow: 0 2px 10px rgba(0,0,0,.18); }")

# 빈 칸은 연한 칸 + 번호로 (미리보기용, 완성본은 4칸이 다 찬다)
rep("""    state.photos.forEach((p, i) => {
      const x = WIN_X[i % 2], y = WIN_Y[Math.floor(i / 2)];""", """    for (let i = 0; i < 4; i++) if (!state.photos[i]) {
      const x = WIN_X[i % 2], y = WIN_Y[Math.floor(i / 2)];
      g.fillStyle = 'rgba(255,255,255,.55)'; g.fillRect(x, y, CW, CH);
      g.fillStyle = 'rgba(0,0,0,.25)'; g.font = `700 160px ${FONT}`; g.textAlign = 'center'; g.textBaseline = 'middle';
      g.fillText(String(i + 1), x + CW / 2, y + CH / 2);
    }
    state.photos.forEach((p, i) => {
      if (!p) return;
      const x = WIN_X[i % 2], y = WIN_Y[Math.floor(i / 2)];""")

# 미리보기 그리기
rep("  async function applyStyle() {\n", """  async function paintMini() {
    const m = $('miniStrip'); if (!m) return;
    await frameReady;
    const g = m.getContext('2d'); g.drawImage(composeStrip(), 0, 0, m.width, m.height);
  }
  async function applyStyle() {
    paintMini();
""")
rep("    const box = $('thumbs').children[idx]; box.innerHTML = ''; box.appendChild(img);\n",
    "    const box = $('thumbs').children[idx]; box.innerHTML = ''; box.appendChild(img);\n    paintMini();\n")
rep("    resetThumbs(); updateShootBtn();\n  }", "    resetThumbs(); updateShootBtn(); paintMini();\n  }")
open(P, 'w', encoding='utf8').write(s)
print('ok')
